# Changelog

## 2026-12-21 — Initial report

### Setup
- Applied template capability packs, one at a time: `connectors`, `analytics`, `visuals`; then one
  workspace install. No pack reported preserved files.
- Found the semantic model by name (one exact match: `sm_smart_device_wh` in `smart_device_analytics_WS`)
  and registered it as connector `smartdevice` (delegated auth).
- Built the local metadata catalog: 11 tables, 96 columns, 9 relationships, 0 measures.

### Queries
- Wrote and validated 11 DAX queries across three folders (`executive`, `portfolio`, `operations`).

### Report
- Replaced the template welcome view with the report shell (sidebar navigation, theme toggle) and four
  pages: Home & guide, Executive summary, Portfolio, Operations.
- Added the executive theme (navy/gold, Source Serif 4 + Source Sans 3) for light and dark mode.
- Added `QueryRegion` for consistent loading, error (with Retry), empty and loaded states.

### Layout fixes found in browser validation
- Visuals now render inside fixed-height wrappers (a chart had collapsed to ~100 px).
- Status donut widened (grid 3/5 + 2/5) so its toolbar no longer spills out of the card.
- Phone top bar made non-sticky so it cannot cover content.

### Validation
- Moved chart specs to static JSON so all 6 are schema-validated.
- Updated app and auth tests to the new home page.
- Browser-validated all pages at 1440, 1024 and 375 px: no overlap, no overflow, no console errors.

### Language
- Translated all user-facing text to English (navigation, titles, subtitles, guide, axes, tooltips,
  table headers, KPI labels, messages, date formats).

### Documentation
- Added this `docs/` folder and a project README; the template README moved to `docs/template-workspace.md`.

## 2026-12-21 — Pipeline review, counting fix and publication

### Counting fix (D13)
- Reading the synced Fabric definitions showed `fact_device` is keyed by `(Device_ID, file_date)` and keeps
  every load. The report had added three loads together (12,267 "devices").
- All device queries now filter to the latest `file_date` and count distinct `Device_ID`:
  6,541 devices; 4,028 discontinued, 2,493 active, 20 recalled. Validated against the live model.
- KPI subtitle and the home page's "About the data" text now explain the rule.

### Documentation
- Rewrote [data-pipeline.md](data-pipeline.md) from the real item definitions (5 pipelines, 16 notebooks,
  4 Dataflows Gen2, 1 copy job, 2 stored procedures) and listed the pipeline issues found.
- Updated overview, data model, queries and decisions (D13–D15).

### Publication
- Published to `smart_device_analytics_WS` with an explicit `--workspace-id` (the first `rayfin up` had
  gone to the development workspace, which was still the active target).
- Added the app to the GitHub repository under `apps/smart-device-report/`.
