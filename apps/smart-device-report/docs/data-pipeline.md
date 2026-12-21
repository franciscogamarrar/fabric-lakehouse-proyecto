# Data pipeline

This document describes how data reaches the report, end to end. It is based on the **real Fabric item
definitions** that the workspace `smart_device_analytics_WS` syncs to Git, in the `fabric/` folder of this
repository (pipelines, notebooks, Dataflows Gen2, the copy job, the warehouse SQL project and the semantic
model), cross-checked against the live data. Statements that are inferred rather than read from a
definition are marked **(inferred)**.

## Architecture at a glance (medallion)

```text
 CSV files per load date          Spark notebooks            Notebooks + Dataflows Gen2        Stored procedures
 lh_bronze/Files/smart-device/ ─► lh_silver.dbo.<entity> ─►  lh_gold.dbo.<dim_*|fact_device> ─► wh_smart_device.dbo.*
 bronze-data/bronze-data/                (overwrite)          (MERGE / replace + log_cargas)     (full + incremental)
   <p_file_date>/*.csv                                                                                   │
                                                                                                         ▼
                                    This app  ◄── DAX ── sm_smart_device_wh (Direct Lake over the warehouse)
```

| Layer | Fabric item | Role |
|-------|-------------|------|
| Bronze | `lh_bronze` (lakehouse) | Raw CSV files, one folder per load date |
| Silver | `lh_silver` (lakehouse) | Typed, renamed Delta tables, one per entity, rebuilt on every run |
| Gold | `lh_gold` (lakehouse) | Star schema: `fact_device` + 9 dimensions, plus the load log `log_cargas` |
| Serving | `wh_smart_device` (warehouse) | Copy of the gold tables, loaded by stored procedures |
| Semantic | `sm_smart_device_wh` (semantic model) | Direct Lake model over the warehouse; source of this report |
| Report | this app, plus `report-quick-summary` (Power BI report) | Consumers |

## Orchestration

Everything runs from one parent pipeline, **`PL_Process_Smart_Device`**, which calls four child pipelines
in sequence. Each step starts only if the previous one **succeeded**.

| # | Activity | Child pipeline | Parameters passed | Retry |
|---|----------|----------------|-------------------|-------|
| 1 | Invoke Ingestion | `pl_ingest_smart_device` | `p_file_date`, `p_environment` | 2 × 60 s |
| 2 | Invoke Trasformation | `Pipeline_Trasformation_smart_device` | — | none |
| 3 | Invoke Analyze | `PL_analyze_smart_device` | `p_date` = `p_file_date` | none |
| 4 | Invoke Refresh Report | `pl_report_smart_data` | — | none |

Parent parameters: `p_file_date` (string, default `2025-07-14`) and `p_environment` (string, default
`Development`). All activities have a 12-hour timeout. No schedule trigger is stored in the definition, so
runs are started manually or by a schedule configured in the Fabric UI **(inferred)**.

```text
PL_Process_Smart_Device(p_file_date, p_environment)
 ├─1─► pl_ingest_smart_device          bronze CSV  ─► silver Delta
 ├─2─► Pipeline_Trasformation_…        silver      ─► gold (star schema + log)
 ├─3─► PL_analyze_smart_device         gold        ─► warehouse
 └─4─► pl_report_smart_data            refresh sm_smart_device_wh
```

## Stage 1 — Ingestion: bronze ➜ silver (`pl_ingest_smart_device`)

1. **Get Folder Details** (`GetMetadata`) checks that the folder
   `lh_bronze / Files / smart-device/bronze-data/bronze-data/<p_file_date>` exists.
2. **If folder exist** (`IfCondition` on `exists`):
   - **True** → nine notebooks run one after another (each with 2 retries, 60 s apart), receiving
     `p_file_date` and the environment name:

     | Order | Activity | Notebook (`fabric/notebook/ingestion/`) | Silver table |
     |-------|----------|------------------------------------------|--------------|
     | 1 | Ingest Device File | `01.ingestion_file_device` | `device` |
     | 2 | Ingest Model File | `02.Ingestion_file_model` | `model` |
     | 3 | Ingest Brand File | `05.Ingestion_file_brand` | `brand` |
     | 4 | Ingest Category File | `03.Ingestion_file_category` | `category` |
     | 5 | Ingest Operation System File | `06.Ingestion_file_operation_system` | operating system |
     | 6 | Ingest Camera File | `04.Ingestion_file_camera` | camera |
     | 7 | Ingest Physical Spec File | `09. Ingestion_folder_phisical_spec` | physical spec |
     | 8 | Ingest Display File | `08.Ingestion_folder_display` | display |
     | 9 | Ingest Connectivity File | `07.Ingestion_file_conectivity` | connectivity |

     The run order is set by the pipeline's dependencies, not by the notebook numbering. Display and
     physical spec are read from **folders** (several files), the others from single CSV files.
   - **False** → the **Email Error** notebook (`fabric/notebook/Email/Email Error`) sends an alert that the
     day's folder is missing.

What every ingestion notebook does (pattern taken from `01.ingestion_file_device`):

1. `%run Configuration` loads `Bronze_folder_path`
   (`abfss://smart_device_analytics_WS@onelake.dfs.fabric.microsoft.com/lh_bronze.Lakehouse/Files/smart-device/bronze-data/bronze-data`).
2. `%run common_function` loads shared helpers (`add_ingestion_date`, `cargar_tabla`, `registrar_log`).
3. Reads `<Bronze_folder_path>/<p_file_date>/<entity>.csv` with an **explicit Spark schema** (for example
   `DeviceID` integer, `ReleasedAnnounced` date, `StatusUpdatedAt` timestamp).
4. Selects the required columns (for the device file, `ReleasedYear` is dropped) and renames them to the
   model's names (`DeviceID` → `Device_ID`, `OSID` → `OS_ID`, `StatusUpdatedAt` → `Status_updated`, …).
5. Adds lineage columns: `Ingestion_date` (current timestamp), `Enviroment` (sic, the environment
   parameter) and `file_date` (the load date parameter).
6. Writes the Delta table to `lh_silver` with `mode("overwrite")` and `overwriteSchema`. The silver table
   therefore holds **only the latest load date**; overwrite is atomic in Delta, so the table is never empty
   or half-written.

## Stage 2 — Transformation: silver ➜ gold (`Pipeline_Trasformation_smart_device`)

Ten steps run strictly in sequence:

| Order | Activity | Engine | Item | Gold target |
|-------|----------|--------|------|-------------|
| 1 | DF Trasformation Brand | Dataflow Gen2 | `01-trasnformation_table_brand` | `dim_brand` |
| 2 | DF Trasformation Camera | Dataflow Gen2 | `02-trasformation_table_camera` | `dim_camera` |
| 3 | DF Trasformation Cennectivity | Dataflow Gen2 | `03-trasformation_table_conectivity` | `dim_connectivity` |
| 4 | DF Trasformation Operation System | Dataflow Gen2 | `04-trasformation_table_operation_system` | `dim_oprating_system` |
| 5 | Trasformation Category | Notebook | `01.Trasformation_table_category` | `dim_category` |
| 6 | Trasformation Device | Notebook | `02.Trasnformation_table_device` | `fact_device` |
| 7 | Trasformation Model | Notebook | `03.Trasformation_table_model` | `dim_model` |
| 8 | Trasformation Display | Notebook | `04.Trasformation_table_display` | `dim_display` |
| 9 | Trasformation Physiscal Specs | Notebook | `06.Trasformation_table_phisical_spec` | `dim_physical_spec` |
| 10 | Trasformation Date Time | Notebook | `05Creation_dim_time` | `dim_date` |

Dataflows have no retry; notebooks retry twice, 60 s apart.

### Dataflows Gen2 (small, simple dimensions)

Example: `01-trasnformation_table_brand` reads `lh_silver.brand`, replaces empty `Hardware_Designer` and
`manufacturer` values with `unknown`, removes the `Enviroment` column and writes `lh_gold.dbo.dim_brand`
with update method **Replace** (full overwrite) and Fast Copy staging. Because Dataflows do not call
`registrar_log`, **these four dimensions never appear in `log_cargas`**.

### Notebooks (fact and larger dimensions)

They use the shared function `cargar_tabla` from `fabric/notebook/includes/common_function`:

1. Drop rows whose key is null.
2. Keep one row per key: either the newest by an ordering column (`row_number` over a window) or
   `dropDuplicates`.
3. First run: create the Delta table (optionally partitioned).
4. Later runs: Delta **MERGE** on the key, updating only when a compared column changed
   (`NOT (tgt.c <=> src.c)`, null-safe) and inserting new keys.
5. Call `registrar_log`, which reads the table's latest Delta history entry and **appends** one row to
   `lh_gold.dbo.log_cargas`: table name, version, timestamp, operation, rows inserted, updated and written.

For the fact table (`02.Trasnformation_table_device`): source `lh_silver.dbo.device` without the
`Enviroment` column; key **`(Device_ID, file_date)`**; newest row by `Status_updated`; only `Status`
is compared; partitioned by `file_date`.

> **Consequence for the report.** Because the key includes `file_date`, `fact_device` keeps **one row
> per device per load date**. Today it holds three loads: 2025-07-07 (4,042 rows), 2025-07-14 (1,684) and
> 2025-07-21 (6,541). The latest load contains every device (6,541 unique `Device_ID`s in total), so
> counting all rows would overstate the catalog (12,267). Every device metric in the app is therefore
> evaluated on the **latest `file_date` only** (see [queries.md](queries.md) and decision D13 in
> [decisions.md](decisions.md)).

> **Why the log has duplicate rows.** The device notebook still contains the original hand-written
> MERGE + log block *and* the later call to `cargar_tabla`, so each run writes the fact log entry twice.
> See also the copy job below.

## Stage 3 — Analyze: gold ➜ warehouse (`PL_analyze_smart_device`)

Two `ForEach` loops call stored procedures in `wh_smart_device` (definitions in
`fabric/wh_smart_device.Warehouse/dbo/StoredProcedures/`). The second loop starts after the first succeeds.

| Loop | Procedure | Tables (all from `lh_gold.dbo`) | Logic |
|------|-----------|----------------------------------|-------|
| ForEach Full Load | `sp_full_load(@lh_name, @schema, @table)` | `dim_category`, `dim_brand`, `dim_camera`, `dim_connectivity`, `dim_oprating_system`, `dim_date` | `DROP TABLE` if it exists, then `SELECT * INTO <table> FROM lh_gold.dbo.<table>` |
| ForEach Incremental Load | `sp_incremental_load(@lh_name, @schema, @table, @date)` | `fact_device`, `dim_model`, `dim_display`, `dim_physical_spec` | If the table exists: `DELETE … WHERE file_date = @date`, then `INSERT … SELECT * … WHERE file_date = @date`. Otherwise `SELECT * INTO` the whole table. `@date` defaults to today. |

The delete-then-insert by `file_date` makes the incremental load **idempotent**: re-running a date replaces
that date's rows instead of duplicating them. Both procedures build dynamic SQL with `sp_executesql` and
`PRINT` it for troubleshooting.

`log_cargas` is **not** in either list, so the pipeline does not move the load log to the warehouse.

### Copy job `cp_smart_device`

A batch copy job copies **all 11 tables**, `log_cargas` included, from `lh_gold` (Tables) to
`wh_smart_device`, with auto-create and **Append** write behavior and staging enabled. It is not called by
any pipeline, so it is run manually **(inferred: used for the initial warehouse build)**. It is the only
item in the repository that writes `log_cargas` into the warehouse. Consequences:

- The warehouse log (and therefore the Operations page) is only as recent as the last copy-job run. Today
  the latest logged load is 1 Dec 2026 02:37, while `fact_device[Ingestion_date]` reaches 6 Dec 2026 21:55.
- With **Append**, every copy-job run adds the whole log again, which also produces duplicate log rows.

## Stage 4 — Refresh (`pl_report_smart_data`)

One **Semantic model refresh** activity refreshes `sm_smart_device_wh` with commit mode **Transactional**
(all-or-nothing) for 10 tables: `dim_connectivity`, `dim_brand`, `dim_category`, `dim_camera`,
`dim_oprating_system`, `fact_device`, `dim_date`, `dim_model`, `dim_display`, `dim_physical_spec`.
`log_cargas` is not in the list. For a Direct Lake model this refresh "reframes" the model onto the latest
table versions.

## Semantic model and this app

- `sm_smart_device_wh` points at the warehouse SQL endpoint (`expressions.tmdl`:
  `Sql.Database("<endpoint>.datawarehouse.fabric.microsoft.com", "<warehouse id>")`) and uses Direct Lake
  for all 11 tables. Details: [data-model.md](data-model.md).
- The app registers the model once as the connector `smartdevice`
  (`npx rayfin connector add --type fabric-semanticmodel --workspace-id 0989e84d-… --item-id 0bd571ca-… --name smartDevice`;
  the CLI normalized the name). This wrote `rayfin/rayfin.yml`, generated
  `rayfin/connectors/smartdevice/schema.ts` and wired `packages/frontend/src/lib/connectors.ts`.
- At runtime each visual sends one DAX query through `client.connectors.smartdevice.executeQuery` with the
  signed-in user's identity. Results are not cached; each page visit reads the model's current state.

## Known issues found in the pipeline (not changed by this project)

| # | Issue | Effect | Suggested fix |
|---|-------|--------|---------------|
| 1 | `log_cargas` reaches the warehouse only through the manual copy job | Operations page shows a stale "last load" | Add `log_cargas` to the full-load list in `PL_analyze_smart_device` |
| 2 | Copy job uses Append | Re-runs duplicate warehouse rows | Use overwrite, or keep the job for first builds only |
| 3 | Device notebook logs twice | Duplicate log rows per run | Remove the hand-written block, keep `cargar_tabla` |
| 4 | Dataflow dimensions are not logged | Four dimensions invisible in monitoring | Log after each dataflow, e.g. with a notebook step |
| 5 | Category value `Yes` (11 devices in the latest load) and 85 devices without category | Odd categories in charts | Clean in `01.Trasformation_table_category` |
| 6 | Parent pipeline default `p_file_date` (`2025-07-14`) differs from the ingestion default (`2025-07-07`) | Confusing manual runs | Align the defaults |

## Build and release pipeline for the app

There is no CI/CD workflow for the app (no `.github/workflows`). It is built and published with the Rayfin
CLI:

| Step | Command | What happens |
|------|---------|--------------|
| Install | `npm install --ignore-scripts --no-audit --no-fund` | Installs all workspace packages from the single lockfile |
| Quality gates | `npm run typecheck`, `npm run build`, `npm run lint`, `npm test`, `npm run validate:visual` | See [development.md](development.md#validation) |
| Publish | `npx rayfin up` (preview first) | Builds and uploads the static site to Fabric static hosting with `assetAccess: protected` |

A CI pipeline could run the same commands in order; see [development.md](development.md#suggested-ci).
