# Smart Device — Executive & Operational Report

> This repository contains an end-to-end **Microsoft Fabric lakehouse** (medallion architecture: Bronze, Silver, Gold,
> pipelines with incremental loads, a warehouse and a Power BI semantic model) in [`fabric/`](fabric/), and the
> **Smart Device report app** built on top of it in [`apps/smart-device-report/`](apps/smart-device-report/).

A Microsoft Fabric App (React + Vite, built on the Rayfin "Universal App" template) that turns the
**`sm_smart_device_wh`** Power BI semantic model into an executive, read-only report about a catalog of
smart devices (smartphones, tablets, PDAs, wearables and more).

The report has a **home page with a usage guide** and **three report pages**:

| # | Page | Question it answers | What it shows |
|---|------|---------------------|---------------|
| 00 | Home & guide | What is this report and how do I use it? | Purpose, page overview, how-to steps, tips, data notes |
| 01 | Executive summary | How large is the portfolio and how has it evolved? | 4 KPIs, launches by year, portfolio status, devices by category |
| 02 | Portfolio | Which brands and platforms dominate the catalog? | Top 15 brands, top 10 platforms, top-100 brand comparison table |
| 03 | Operations | Is the data up to date and is anything to act on? | Load freshness KPIs, loads by table, load history, recalled devices |

All figures are queried **live** from the semantic model with DAX every time a page opens. Nothing is
hard-coded or sampled. Device counts use the **latest catalog load** (see
[decisions D13](apps/smart-device-report/docs/decisions.md#d13-count-devices-on-the-latest-load-only)).

**Published app:** https://magic-field-dd661265c3-brazilsouth.webapp.fabricapps.net (Microsoft sign-in
required; item `smart-device` in the `smart_device_analytics_WS` workspace).

## Where this fits in the repository

```text
fabric-lakehouse-proyecto/
├── fabric/                     # Fabric items synced by workspace Git integration (do not edit by hand)
│   ├── Pipeline/               # PL_Process_Smart_Device and its 4 child pipelines
│   ├── notebook/               # ingestion, transformation, includes, email notebooks
│   ├── Data Fow Gen2/          # 4 dimension dataflows
│   ├── Copy Job/               # cp_smart_device
│   ├── lh_bronze / lh_silver / lh_gold .Lakehouse
│   ├── wh_smart_device.Warehouse   # tables + stored procedures
│   └── sm_smart_device_wh.SemanticModel
└── apps/smart-device-report/   # ← this app (React + Rayfin) and its documentation
```

The app lives in [`apps/smart-device-report/`](apps/smart-device-report/) and the Fabric items in [`fabric/`](fabric/).
The end-to-end data flow is documented in [docs/data-pipeline.md](apps/smart-device-report/docs/data-pipeline.md).

### Files not stored in Git

To keep the repository small, this folder holds the app's own source, configuration, tests and docs.
These are **not** committed:

| Not committed | Why | How to get it back |
|---------------|-----|--------------------|
| `node_modules/`, `dist/`, `*.tsbuildinfo` | Build output | `npm install`, `npm run build` |
| `rayfin/.env`, `rayfin/.deployments.json`, `packages/frontend/.env.local` | Machine- and deployment-specific values | Created by `npx rayfin dev` / `npx rayfin up` |
| `.schema/`, `.fabric-app-semantic-model-tools-*` | Local metadata cache | `npm run schema:refresh` |
| `.agents/`, `scripts/`, `AGENTS.md` | Generic Rayfin template tooling (skills, pack scaffolder, visual-spec validator); not app code | Scaffold a new Universal App from the Rayfin template and copy these folders in |
| `package-lock.json` | 514 KB lockfile | `npm install` regenerates it; versions follow the ranges in each `package.json` |

`npm run pack:add`, `npm run test:template` and `npm run validate:visual` need the template `scripts/`
folder; every other command works as is.

## Documentation

| Document | Contents |
|----------|----------|
| [docs/overview.md](apps/smart-device-report/docs/overview.md) | What was built, for whom, and the end-to-end flow |
| [docs/architecture.md](apps/smart-device-report/docs/architecture.md) | Workspace structure, runtime architecture, authentication, file-by-file map |
| [docs/data-model.md](apps/smart-device-report/docs/data-model.md) | The `sm_smart_device_wh` model: tables, columns, relationships, data-quality notes |
| [docs/data-pipeline.md](apps/smart-device-report/docs/data-pipeline.md) | How data reaches the model (lakehouse gold layer, load log) and how the app reads it |
| [docs/queries.md](apps/smart-device-report/docs/queries.md) | Every DAX query: purpose, logic, output columns, validated results |
| [docs/report-pages.md](apps/smart-device-report/docs/report-pages.md) | Page-by-page description of every visual, and the visual design system |
| [docs/decisions.md](apps/smart-device-report/docs/decisions.md) | Why things were done the way they were (decision log) |
| [docs/development.md](apps/smart-device-report/docs/development.md) | Setup, commands, local development, validation, deployment, troubleshooting |
| [docs/changelog.md](apps/smart-device-report/docs/changelog.md) | Chronological record of the work |
| [docs/template-workspace.md](apps/smart-device-report/docs/template-workspace.md) | Original reference for the underlying Rayfin Universal App template |

## Quick start

Requirements: Node.js 22 or 24 (see [development.md](apps/smart-device-report/docs/development.md#prerequisites)), a Microsoft Entra
account with read access to the `smart_device_analytics_WS` Fabric workspace, and a Fabric capacity for the
development backend.

```powershell
cd apps/smart-device-report
npm install --ignore-scripts --no-audit --no-fund
npx rayfin login
npm run dev
```

Then open the local URL printed by the dev server (normally `http://localhost:5173`).

## Tech stack

- **Frontend:** React 19, Vite 8, TypeScript 6, Tailwind CSS v4
- **Platform:** Microsoft Fabric Apps via Rayfin (`@microsoft/rayfin-*` 2.1)
- **Data access:** Rayfin `fabric-semanticmodel` connector (delegated, per-user identity) running DAX
- **Visuals:** `@microsoft/fabric-visuals` (Vega-Lite charts, KPI cards) and `@microsoft/fabric-datagrid`
- **Tests:** Vitest + Testing Library

## Access model

The app is **protected**: users sign in with Microsoft (inside or outside the Fabric portal) before any
content renders, and every query runs with the signed-in user's own permissions on the semantic model.
See [decisions.md](apps/smart-device-report/docs/decisions.md#d1-authentication-stays-on) for why the app cannot be made anonymous.
