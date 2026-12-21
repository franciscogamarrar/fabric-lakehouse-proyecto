# DAX queries

All queries live in `packages/frontend/src/queries/<page>/` as `.dax` files, imported as raw text
(`?raw`) by the folder's `index.ts`. Each `index.ts` also exports the query's **column metadata**: the
exact raw column name returned by the model, a bracket-free alias used in charts, an English display name,
and a number or date format.

## Rules followed

- **Validated before use.** Every query was executed against the live model with
  `npx fabric-app-semantic-model-tools run-dax-query --alias smartdevice` and its columns, row count and
  values were compared with the plan before any UI consumed it.
- **Raw aggregation is justified.** The model ships no measures (confirmed from a complete metadata
  catalog: `info_view_measures` has 0 rows), so counts are computed with `COUNTROWS` / `DISTINCTCOUNT`.
- **Latest load only.** `fact_device` keeps one row per device per load date (`file_date`). Every
  device query declares `VAR LatestLoad = TREATAS({ MAX('fact_device'[file_date]) }, 'fact_device'[file_date])`
  and applies it as a filter, and counts `DISTINCTCOUNT('fact_device'[Device_ID])`. Without it, the three
  stored loads would be added together (12,267 instead of 6,541 devices). See decision D13.
- **Bounded results.** Each query aggregates or uses `TOPN`, so result size is known in advance.
- **One `EVALUATE` per file.** Required by the tooling and the connector.
- **Exact model names**, including typos such as `'dim_oprating_system'`.

## Executive summary (`queries/executive/`)

### `kpis.dax` — headline indicators

```dax
DEFINE
    VAR LatestLoad = TREATAS({ MAX('fact_device'[file_date]) }, 'fact_device'[file_date])
EVALUATE
ROW(
    "Dispositivos", CALCULATE(DISTINCTCOUNT('fact_device'[Device_ID]), LatestLoad),
    "Marcas", CALCULATE(DISTINCTCOUNT('fact_device'[Brand_ID]), LatestLoad),
    "Modelos", CALCULATE(DISTINCTCOUNT('fact_device'[Model_ID]), LatestLoad),
    "Plataformas", CALCULATE(DISTINCTCOUNT('fact_device'[OS_ID]), LatestLoad)
)
```

One row. Devices = unique devices in the latest load; Brands/Models/Platforms = distinct keys referenced
by those devices. Validated result: `6,541 | 559 | 6,499 | 301`.

### `devices-by-year.dax` — launches per year

`SUMMARIZECOLUMNS('dim_date'[anio], LatestLoad, "Dispositivos", DISTINCTCOUNT('fact_device'[Device_ID]))`, ordered by year.
Year comes from `dim_date` through `fact_device[Released_Announced]`. 28 rows, first year 1989.

### `devices-by-status.dax` — portfolio status

Grouped by `'fact_device'[Status]`. 3 rows: Discontinued 4,028, Active 2,493, Recalled 20.

### `devices-by-category.dax` — composition

Grouped by `'dim_category'[Device_Category]` (via `dim_model`). 12 rows (Smartphone 4,648 first), including a blank category (85)
that the page relabels "Uncategorized", and the suspicious value `Yes` (11).

## Portfolio (`queries/portfolio/`)

### `top-brands.dax`

`TOPN(15, SUMMARIZECOLUMNS('dim_brand'[brand], LatestLoad, "Dispositivos", DISTINCTCOUNT('fact_device'[Device_ID])), [Dispositivos], DESC)`.
Top result: Samsung 910; LG 355; HTC 290.

### `top-platforms.dax`

Same pattern over `'dim_oprating_system'[platform]`, top 10. Top result: Google Android 3,852;
Windows (mobile-class) 1,850; Symbian 251.

### `brand-detail.dax` — comparison table

```dax
EVALUATE
TOPN(100,
    SUMMARIZECOLUMNS(
        'dim_brand'[brand], 'dim_brand'[manufacturer],
        LatestLoad,
        "Dispositivos", DISTINCTCOUNT('fact_device'[Device_ID]),
        "Modelos", DISTINCTCOUNT('fact_device'[Model_ID]),
        "Activos", CALCULATE(DISTINCTCOUNT('fact_device'[Device_ID]), 'fact_device'[Status] = "Active"),
        "Ultimo lanzamiento", MAX('fact_device'[Released_Announced])
    ),
    [Dispositivos], DESC)
ORDER BY [Dispositivos] DESC
```

Up to 100 brand × manufacturer rows (106 returned because of ties at the cut-off, which `TOPN` keeps).
The grid totals **Devices** and **Active** (additive counts of the fetched rows). **Models** is deliberately
not totaled, because distinct counts are not additive. Note that a brand with several manufacturers appears
on several rows, so per-brand figures here can differ slightly from the Top 15 chart (e.g. LG 351 vs 355).

## Operations (`queries/operations/`)

### `freshness.dax`

```dax
EVALUATE
ROW(
    "Ultima carga", MAX('log_cargas'[timestamp]),
    "Total cargas", COUNTROWS('log_cargas'),
    "Ultima ingesta", MAX('fact_device'[Ingestion_date]),
    "Retirados", CALCULATE(DISTINCTCOUNT('fact_device'[Device_ID]), LatestLoad, 'fact_device'[Status] = "Recalled")
)
```

Validated result: last load 2026-12-01 02:37, 30 log entries, last ingestion 2026-12-06 21:55, 20 recalled.

### `loads-by-table.dax`

Grouped by `'log_cargas'[tabla]`: number of log entries, max Delta version, latest timestamp. 5 rows.

### `load-history.dax`

`SELECTCOLUMNS(TOPN(50, 'log_cargas', 'log_cargas'[timestamp], DESC), …)` with renamed columns. Row-level
detail (30 rows today, since the log has 30 entries).

### `recalled-devices.dax`

```dax
EVALUATE
SUMMARIZECOLUMNS(
    'fact_device'[Device_ID], 'dim_brand'[brand], 'dim_model'[Model], 'fact_device'[Status_updated],
    LatestLoad,
    TREATAS({"Recalled"}, 'fact_device'[Status]),
    "Registros", COUNTROWS('fact_device')
)
ORDER BY 'fact_device'[Status_updated] DESC
```

20 rows. `SUMMARIZECOLUMNS` needs an expression to group columns from several tables, so `[Registros]`
(always 1) is added and then hidden in the grid (`recalledDevicesHiddenColumns`).

## Column naming and formats

| Raw result column | Alias in code | Display name |
|-------------------|---------------|--------------|
| `[Dispositivos]` | `Dispositivos` | Devices |
| `dim_date[anio]` | `Anio` | Launch year |
| `fact_device[Status]` | `Estado` | Status |
| `dim_category[Device_Category]` | `Categoria` | Category |
| `dim_brand[brand]` | `Marca` | Brand |
| `log_cargas[tabla]` | `Tabla` | Table |
| … | … | see each `index.ts` |

Aliases keep the Spanish names used in the DAX output so they match the queries one-to-one; only display
names are shown to users. Counts use format `#,0`; dates use `mm/dd/yyyy` and `mm/dd/yyyy hh:mm`.
KPI dates are formatted in code (`formatDateTime`, `en-US`) without time-zone shifting, because the
connector returns wall-clock values without an offset.

## Adding or changing a query

1. Check the model metadata first:
   `npx fabric-app-semantic-model-tools query-schema --search "<concept>"`.
2. Write the `.dax` file next to its page's other queries.
3. Run it: `npx fabric-app-semantic-model-tools run-dax-query --dax <file> --alias smartdevice`.
4. Add its import and column metadata to the folder's `index.ts`, keyed by the exact returned column names.
5. Render it inside a `QueryRegion` on the page.
