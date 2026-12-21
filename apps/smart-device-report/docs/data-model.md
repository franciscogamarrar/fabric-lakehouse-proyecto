# Data model: `sm_smart_device_wh`

| Property | Value |
|----------|-------|
| Item type | Power BI semantic model |
| Fabric workspace | `smart_device_analytics_WS` (`0989e84d-4c4c-41e6-9818-98a2b98f0d0a`) |
| Item ID | `0bd571ca-46e8-448c-b235-3ef86ff89b8d` |
| Storage mode | Direct Lake (all 11 tables) over the warehouse `wh_smart_device` |
| App connector name | `smartdevice` |
| Shipped measures | **None** (the model defines 0 measures) |

All facts below come from the model's own metadata (`INFO.VIEW.*`), cached locally by
`fabric-app-semantic-model-tools query-schema`. Column statistics are not available for Direct Lake tables,
so value ranges are not documented from statistics.

## Schema (star with one snowflake branch)

```text
                    dim_brand      dim_camera     dim_connectivity
                         ▲              ▲                ▲
                         │ Brand_ID     │ Camera_ID      │ Connectivity_ID
 dim_date ◄─fecha── fact_device ──────────────────────────────────────────
 (Released_Announced)    │ Display_ID   │ OS_ID          │ Physical_Spec_ID   │ Model_ID
                         ▼              ▼                ▼                    ▼
                   dim_display  dim_oprating_system  dim_physical_spec    dim_model ──Category_ID──► dim_category

 log_cargas  (standalone load log, no relationships)
```

All 9 relationships are active, many-to-one, single direction (dimension filters fact):

| From (many) | To (one) |
|-------------|----------|
| `fact_device[Brand_ID]` | `dim_brand[Brand_ID]` |
| `fact_device[Camera_ID]` | `dim_camera[Camera_ID]` |
| `fact_device[OS_ID]` | `dim_oprating_system[os_id]` |
| `fact_device[Connectivity_ID]` | `dim_connectivity[Connectivity_ID]` |
| `fact_device[Display_ID]` | `dim_display[Display_ID]` |
| `fact_device[Model_ID]` | `dim_model[Model_ID]` |
| `fact_device[Physical_Spec_ID]` | `dim_physical_spec[physical_spec_ID]` |
| `fact_device[Released_Announced]` | `dim_date[fecha]` |
| `dim_model[Category_ID]` | `dim_category[Category_ID]` |

Because `dim_category` filters `dim_model`, which filters `fact_device`, category totals work through the
snowflake without any extra relationship.

## Tables and columns

Every table also has `Ingestion_date` (date) and `file_date` (text) lineage columns, and a hidden internal
`RowNumber` column. They are omitted below except where the report uses them.

### `fact_device` — one row per device per load date

Key: `(Device_ID, file_date)`. At build time it held 12,267 rows from three loads (2025-07-07: 4,042;
2025-07-14: 1,684; 2025-07-21: 6,541). The latest load contains all 6,541 devices, so the report counts
devices on the latest `file_date` only.

| Column | Type | Notes |
|--------|------|-------|
| `Device_ID` | Integer | Device identifier |
| `Brand_ID`, `Model_ID`, `Display_ID`, `Camera_ID`, `Connectivity_ID`, `OS_ID`, `Physical_Spec_ID` | Integer | Foreign keys |
| `Released_Announced` | Date | Release/announcement date; joins `dim_date[fecha]` |
| `Status` | Text | `Active`, `Discontinued`, `Recalled` |
| `Status_updated` | Date | When the status last changed |
| `Ingestion_date` | Date | When the record was ingested (used on the Operations page) |
| `file_date` | Text | Load date (source folder name); used to select the latest load |

### Dimensions

| Table | Columns used by the report | Other columns |
|-------|----------------------------|---------------|
| `dim_brand` | `brand`, `manufacturer` | `Brand_ID`, `Hardware_Designer` |
| `dim_model` | `Model` | `Model_ID`, `Category_ID`, `Code_name` |
| `dim_category` | `Device_Category` | `Category_ID` |
| `dim_oprating_system` (sic) | `platform` | `os_id` |
| `dim_date` | `anio` (year) | `fecha`, `date_id`, `trimestre`, `mes`, `nombre_mes`, `anio_mes`, `semana_anio`, `dia`, `dia_semana`, `nombre_dia`, `es_fin_semana` |
| `dim_display` | — | `Display_ID`, `resolution`, `color_depth`, `illumation` (sic), `refresh_rate` |
| `dim_camera` | — | `Camera_ID`, `Camera_Resolution`, `Effective_Pixel`, `Image_Format`, `Video_Recording`, `flash` |
| `dim_connectivity` | — | `Connectivity_ID`, `usb`, `usb_connector`, `Bluetooth`, `nfc`, `sim_card_slot` |
| `dim_physical_spec` | — | `physical_spec_ID`, `width`, `height`, `depth`, `mass`, `ram_capacity`, `controller`, `battery_capacity` (all text) |

### `log_cargas` — load log (Spanish: "load log")

| Column | Type | Meaning |
|--------|------|---------|
| `tabla` | Text | Target table, e.g. `lh_gold.dbo.fact_device` |
| `version` | Integer | Delta table version produced by the operation |
| `timestamp` | Date/time | When the operation ran |
| `operation` | Text | `CREATE OR REPLACE TABLE AS SELECT` or `MERGE` |
| `insertadas` | Text | Rows inserted (stored as text) |
| `actualizadas` | Text | Rows updated (stored as text) |
| `filas_escritas` | Text | Rows written (stored as text) |

## Data-quality notes found while building

These are properties of the source data, not of the app. The report shows them as they are.

1. **No measures.** Every business number is computed in the report's DAX (see [queries.md](queries.md)).
2. **85 devices (latest load) have no category** (blank `Device_Category`). The report labels them "Uncategorized".
3. **11 devices (latest load) have the category `Yes`**, which looks like a loading error in `dim_category`.
4. **Duplicated load-log rows.** Each load event appears 2 or more times in `log_cargas` with identical
   values (e.g. the first `fact_device` load is logged 8 times). The causes are in the pipeline: the device
   notebook logs twice and the copy job appends (see [data-pipeline.md](data-pipeline.md)). Counts of "loads" on the Operations page
   therefore count log entries, not distinct load events.
5. **Counts stored as text** in `log_cargas` (`insertadas`, `actualizadas`, `filas_escritas`), so they
   cannot be summed without conversion. The report displays them as-is.
6. **Typos in object names** (`dim_oprating_system`, `illumation`) are kept exactly, because DAX must use
   the model's real names.
7. **Mixed languages** in names (`anio`, `fecha`, `tabla` vs. `Status`, `brand`). The report translates
   them into English display names; the model is unchanged.
