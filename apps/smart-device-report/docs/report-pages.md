# Report pages and design

## Navigation

A sidebar (desktop) or top bar (tablet/phone) lists four entries, numbered like chapters:

| Entry | URL hash | Component |
|-------|----------|-----------|
| 00 Home & guide | `#/home` (default) | `pages/home-page.tsx` |
| 01 Executive summary | `#/executive` | `pages/executive-page.tsx` |
| 02 Portfolio | `#/portfolio` | `pages/portfolio-page.tsx` |
| 03 Operations | `#/operations` | `pages/operations-page.tsx` |

The sidebar also shows the data source and a light/dark mode toggle.

## 00 Home & guide

No queries; loads instantly after sign-in.

- **Hero:** report name and a plain-language description of what it covers.
- **What you will find:** three clickable cards (one per page) with the question each page answers and its
  contents. Clicking opens the page.
- **How to use this report:** a three-step reading order (Executive summary → Portfolio → Operations, and
  check the latest load date before presenting numbers) plus four tips: hover for exact values, sort/filter
  tables from their headers, copy any chart or table as an image, switch light/dark mode.
- **About the data:** source model, counting unit, how the year is derived, status meanings, origin of the
  load data.

## 01 Executive summary — "Portfolio overview"

| Section | Visual | Query | Size |
|---------|--------|-------|------|
| Key indicators | 4 KPI cards: Devices, Brands, Models, Platforms | `kpis.dax` | natural height |
| Trend and status | Bar chart "Launches by year" (3/5 width) | `devices-by-year.dax` | 24 rem |
| | Donut "Portfolio status" (2/5 width) | `devices-by-status.dax` | 24 rem |
| Composition | Horizontal bar "Devices by category" with value labels | `devices-by-category.dax` | 28 rem |

## 02 Portfolio — "Brands and platforms"

| Section | Visual | Query | Size |
|---------|--------|-------|------|
| Concentration | Horizontal bar "Top 15 brands" (1/2 width) | `top-brands.dax` | 32 rem |
| | Horizontal bar "Top 10 platforms" (1/2 width) | `top-platforms.dax` | 32 rem |
| Brand detail | Data grid "Top 100 brands": Brand, Manufacturer, Devices, Models, Active, Latest launch; sortable, filterable, total row | `brand-detail.dax` | 32 rem, scrolls inside |

## 03 Operations — "Data health and alerts"

| Section | Visual | Query | Size |
|---------|--------|-------|------|
| Data freshness | 4 KPI cards: Latest load, Logged loads, Latest ingestion, Recalled devices | `freshness.dax` | natural height |
| Load activity | Horizontal bar "Loads by table" (2/5 width) | `loads-by-table.dax` | 24 rem |
| | Data grid "Load history", latest 50 entries (3/5 width) | `load-history.dax` | 24 rem |
| Alerts | Data grid "Recalled devices": Device ID, Brand, Model, Status updated | `recalled-devices.dax` | 24 rem |

## States every visual handles

| State | What the user sees |
|-------|-------------------|
| Loading | A card of the final size with a pulsing skeleton and a screen-reader "Loading …" label |
| Error | "Could not load data from the model. Check your access to the workspace and try again." + **Retry** |
| Empty | "No data available." |
| Loaded | The KPI card, chart or grid |

## Visual design system

**Direction:** "boardroom" — calm, editorial, executive. Signature detail: a short gold rule under every
page title and gold chapter numbers (00–03).

| Token | Light | Dark | Use |
|-------|-------|------|-----|
| `--color-background` | `#f5f3ee` warm paper | `#121826` deep navy | page |
| `--color-primary` | `#1b2a4a` navy | `#d2b47a` gold | sidebar, primary text accents |
| `--color-gold` | `#a9843f` | `#d2b47a` | rules, numbers, active nav, focus ring |
| `--color-brand` | `#23406e` | `#6f9fe0` | chart fills |
| `--color-card` | `#ffffff` | `#1a2233` | cards |

- **Fonts** (Google Fonts, loaded in `index.html`): *Source Serif 4* for headings, *Source Sans 3* for
  body, labels and KPI numbers.
- **Tokens only:** colors, spacing, radius and text sizes come from `packages/frontend/src/global.css`;
  components use Tailwind utilities that reference them.
- **Charts** read the same tokens at runtime through `useCssTheme()`, so they switch with dark mode.
- **Accessibility:** keyboard-reachable navigation with visible focus rings, `aria-current` on the active
  page, labeled regions, decorative icons hidden from screen readers, minimum text size 12 px.

## How overlapping is prevented

Validated in the browser at 1440 px, 1024 px and 375 px widths on every page with an automated check for
intersecting cards, content spilling out of a card, and horizontal page overflow (all zero):

- Fixed-height wrappers for every chart and grid; visuals fill them (`h-full`).
- `min-w-0` on grid items so charts shrink instead of overflowing.
- Category axes use a label length limit (`labelLimit`) and year labels are angled with overlap thinning.
- The narrow status donut got a wider column (2/5) and a short subtitle so its toolbar fits.
- Tables scroll inside their own card; the page never scrolls sideways.
- The phone top bar is not sticky, so it never covers content.
