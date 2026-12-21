# Decision log

Each entry records what was decided, why, and what it implies for future work.

## D1. Authentication stays on

**Decision:** Users must sign in with Microsoft before seeing anything. Hosted assets stay `protected`.

**Why:**
- The project rules (`AGENTS.md`) require Fabric authentication, the `AuthGate`, and disabled password auth.
- The semantic-model connector uses **delegated** auth: queries run as the signed-in user. Without a user
  there is no identity to query the model with, so an anonymous page would have no data.
- It keeps the model's own permissions (and any row-level security added later) in force.

**Implication:** A link open to anyone without sign-in is not possible with this app. For fully public
access, Power BI's *Publish to web* on a report built in Power BI is the usual route, configured outside
this app and subject to the tenant's admin settings.

## D2. Use the published semantic model, not raw tables

**Decision:** Read `sm_smart_device_wh` through the Rayfin `fabric-semanticmodel` connector.

**Why:** It was the source requested. It already holds the relationships between fact and dimensions, so
the report reuses the modeled star schema instead of re-joining lakehouse tables in SQL.

## D3. Compute counts in DAX because the model has no measures

**Decision:** Use `COUNTROWS` / `DISTINCTCOUNT` / `CALCULATE` in the report's queries.

**Why:** The metadata catalog is complete and lists zero measures. The normal rule is to prefer shipped
measures; with none available, explicit aggregation is the documented fallback.

**Implication:** If measures such as `[Total Devices]` are later added to the model, switch the queries to
them so the report and Power BI reports stay consistent.

## D4. Validate every query before building UI on it

**Decision:** Execute each DAX file against the live model, check columns, rows and values, and only then
render it.

**Why:** Avoids charts built on guessed column names or invented values. This caught real data issues
(blank and `Yes` categories, duplicated log rows) that are now documented and labeled.

## D5. Three pages plus a home page, organized by question

**Decision:** Home & guide, Executive summary, Portfolio, Operations.

**Why:** The request asked for an executive and operational report with three navigation pages and a home
page with a usage guide. Each page answers one question, from strategic (size and trend) to tactical
(brands and platforms) to operational (data freshness and alerts).

## D6. Executive visual style

**Decision:** Navy and gold palette, serif headings, generous whitespace, numbered chapters, light and dark
modes.

**Why:** Requested "executive style". Serif headings and restrained color read as a boardroom document;
gold is used sparingly for emphasis so it keeps meaning.

## D7. Fixed-height containers to prevent overlap

**Decision:** Every visual renders inside a wrapper with a definite height; the visual fills it.

**Why:** The request explicitly asked for no overlapping. During browser validation the visual container's
own `height: 100%` collapsed a chart to ~100 px when its parent had no definite height, and a narrow card's
toolbar spilled outside its card. Fixed wrappers, wider columns for narrow visuals, `min-w-0`, label limits
and in-card scrolling fixed both; an automated overlap check passed at three widths.

## D8. Hash routing without a router library

**Decision:** Page state mirrored in `location.hash`.

**Why:** Four static pages do not justify a new dependency. Hash routing works on static hosting and inside
the Fabric portal without server rewrites, and keeps Back/bookmarks working.

## D9. Uncached live queries

**Decision:** Keep the template's uncached query hook.

**Why:** Data must reflect the latest load (the Operations page exists to show freshness). Caching would
need per-user isolation and an expiry policy, which the template intentionally does not provide.

## D10. Static Vega-Lite specs in JSON

**Decision:** Chart specs live as `.json` beside their queries.

**Why:** `npm run validate:visual` can only schema-check static spec files. Moving them from TypeScript to
JSON raised coverage from 0 to 6 checked specs.

## D11. All user-facing text in English

**Decision:** Labels, titles, guide, messages and date formats are in English (`en-US`).

**Why:** Requested so anyone can read the report. Model object names stay as they are (some are Spanish),
and code aliases match the DAX output; only display text was translated.

## D12. Show data-quality issues instead of hiding them

**Decision:** Blank categories are labeled "Uncategorized"; the `Yes` category and duplicate log entries
are shown as they are and documented.

**Why:** Silently filtering them would make the report disagree with the model. Fixing them belongs in the
upstream load, not in the report.

## D13. Count devices on the latest load only

**Decision:** Every device metric filters `fact_device` to `MAX(file_date)` and counts
`DISTINCTCOUNT(Device_ID)`.

**Why:** Reading the transformation notebook in the Fabric Git folder showed the fact key is
`(Device_ID, file_date)`: each load date is kept as its own row. The model holds three loads, and the
latest (2025-07-21) already contains all 6,541 devices. The first version of the report counted rows and
showed 12,267 "devices", which double-counted devices present in several loads. The fix was validated
against the live model before the UI was changed. The model has no measures to reuse, so the filter lives
in each query (`VAR LatestLoad`).

## D14. Document the pipeline from the synced Fabric definitions

**Decision:** [data-pipeline.md](data-pipeline.md) is written from the item definitions in the repository's
`fabric/` folder (pipelines, notebooks, dataflows, copy job, stored procedures, model expression), not from
the load log alone.

**Why:** The load log only covers part of the process (dataflow dimensions never log) and reaches the
warehouse only through a manual copy job, so inference from it was incomplete. The definitions are the
source of truth; anything still inferred is marked as such.

## D15. Keep the app in its own folder of the repository

**Decision:** The app lives in `apps/smart-device-report/`, next to (not inside) the `fabric/` folder.

**Why:** `fabric/` is managed by Fabric Git integration for the workspace. Putting app files there could
make the workspace try to sync them as Fabric items.
