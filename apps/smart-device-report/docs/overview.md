# Overview

## Purpose

The Smart Device report gives two audiences one shared, always-current view of the smart device catalog
stored in Microsoft Fabric:

- **Executives and managers** need the big picture: how big the portfolio is, how it grew over time, which
  brands and platforms dominate, and how much of it is still active.
- **Data and operations owners** need to know whether the numbers can be trusted today: when the lakehouse
  was last loaded, which tables were loaded, and which devices were recalled and need follow-up.

Before this app, answering those questions meant opening the semantic model in Power BI and building ad-hoc
visuals. The app packages the answers into a guided, four-screen report.

## What was built

| Area | Result |
|------|--------|
| Data connection | A Rayfin connector named `smartdevice` pointing at the published semantic model `sm_smart_device_wh` in the workspace `smart_device_analytics_WS` |
| Queries | 11 DAX queries, each executed and validated against the real model before any UI used it |
| Report | Home page (purpose + usage guide) and three pages: Executive summary, Portfolio, Operations |
| Visuals | 8 KPI cards, 6 Vega-Lite charts, 3 data grids |
| Design | Executive visual language (navy + gold, serif headings), light and dark mode, responsive layout with no overlapping elements |
| Language | All user-facing text in English |
| Quality gates | Typecheck, build, lint, 152 unit tests, visual spec schema validation, browser validation at 1440, 1024 and 375 px widths |

## End-to-end flow

```text
CSV ─► lh_bronze ─► lh_silver ─► lh_gold (star + log_cargas) ─► wh_smart_device ─► sm_smart_device_wh (Direct Lake)
                                                                                         │
                                                                                         ▼
            Browser ──sign-in──► Rayfin auth ──► fabric-semanticmodel connector ──DAX──► model
               ▲                                                                         │
               └────────────── typed result tables ─► KPI cards / charts / grids ◄───────┘
```

1. The Fabric pipeline `PL_Process_Smart_Device` ingests dated CSV files through a bronze, silver and gold
   lakehouse (medallion architecture), copies the gold star schema into the warehouse `wh_smart_device` and
   refreshes the model (see [data-pipeline.md](data-pipeline.md)).
2. The semantic model `sm_smart_device_wh` exposes those tables in Direct Lake mode
   (see [data-model.md](data-model.md)).
3. The user opens the app and signs in with Microsoft. No report content renders before sign-in.
4. Each report page runs its DAX queries through the Rayfin connector using the user's own identity
   (see [queries.md](queries.md)).
5. Results are converted into typed data tables and rendered as KPI cards, charts and grids
   (see [report-pages.md](report-pages.md)).

## Key numbers at the time of build (21 Dec 2026)

These values came from the live model during validation and will change as data is reloaded:

- 6,541 devices in the latest load (2025-07-21), 559 brands, 6,499 models, 301 platforms
- Status: 4,028 Discontinued, 2,493 Active, 20 Recalled
- Largest category: Smartphone (4,648); largest brand: Samsung (910); largest platform: Google Android (3,852)
- The fact table also keeps two earlier loads as history (12,267 rows in total); see
  [data-pipeline.md](data-pipeline.md#stage-2--transformation-silver--gold-pipeline_trasformation_smart_device)
- Latest lakehouse load logged: 1 Dec 2026, 02:37; latest device ingestion: 6 Dec 2026, 21:55
