# Development guide

## Prerequisites

| Requirement | Notes |
|-------------|-------|
| Node.js 22.x or 24.x | `package.json` requires ≥ 22.13. The Rayfin CLI 2.1 supports Node 20, 22 and 24 only; it runs on Node 26 with an `EBADENGINE` warning. |
| npm (bundled with Node) | Use the single root lockfile. |
| Microsoft Entra account | Read access to the `smart_device_analytics_WS` workspace and the `sm_smart_device_wh` model. |
| Fabric capacity | Needed for the development backend that `npm run dev` creates (a trial capacity works). |

## Install

```powershell
npm install --ignore-scripts --no-audit --no-fund
```

Always install from the repository root. Do not run installs inside `packages/*` or create nested lockfiles.

## Sign in

```powershell
npx rayfin login
npx rayfin login status
```

## Run locally

```powershell
npm run dev
```

`rayfin dev` checks the license and capacity, ensures a development Fabric workspace and backend exist,
syncs the connector, then starts Vite. On the first run it creates a workspace named like
`smart-device-<timestamp>` and asks to confirm assigning a Fabric capacity; pass `--yes` to accept
non-interactively (`npm run dev -- --yes`). The development workspace used during the build was
`smart-device-20261221-175900699-ca24d41f` on the trial capacity.

If port 5173 is busy, Vite picks the next free port. `rayfin.yml` lists `http://localhost:5173` as the
allowed redirect URI.

## Commands

| Command | Purpose |
|---------|---------|
| `npm run dev` | Local Fabric backend + Vite dev server |
| `npm run typecheck` | Full TypeScript check (`tsc -b`) |
| `npm run build` | Builds shared, data and frontend (`tsc -b --noCheck` + Vite) |
| `npm run build:fabric` | Build for Fabric hosting (writes env with `rayfin env` first) |
| `npm run lint` | ESLint on the frontend |
| `npm test` | Vitest unit tests |
| `npm run validate:visual` | Schema-checks static Vega-Lite specs |
| `npm run schema:sql` / `schema:refresh` | Query / refresh the local model metadata catalog |
| `npm run pack:add -- <pack>` | Applies a template capability pack (one per command) |

Model tools:

```powershell
npx fabric-app-semantic-model-tools query-schema --search "brand"
npx fabric-app-semantic-model-tools run-dax-query --dax packages/frontend/src/queries/executive/kpis.dax --alias smartdevice
```

## Validation

Run once, in order, before publishing. Do not run typecheck and build at the same time (they share
TypeScript build output).

1. `npm run typecheck`
2. `npm run build` — the frontend build skips type checking, so step 1 is still required
3. `npm run lint`
4. `npm test`
5. `npm run validate:visual` — expected result: `status: incomplete`, `coverage: partial`,
   `schemasChecked: 6`, `failures: []`. "Incomplete" only means the validator cannot follow the
   `as VisualizationSpec` references in `specs.ts`; the 6 JSON files themselves are checked.
6. Browser validation: open each page, wait for loading to finish, confirm no error cards, no console
   errors, and no overlapping or overflowing elements at desktop, tablet and phone widths.

Results at the time of build: typecheck, build and lint clean; 152/152 tests passing; 6/6 specs valid;
browser checks clean at 1440, 1024 and 375 px.

### Tests that matter for this app

- `src/App.spec.tsx` — the app opens on the home page with the guide and lists all four pages.
- `src/Root.spec.tsx` — template auth tests: report content appears only after sign-in and disappears on
  sign-out (they look for the "How to use this report" heading).
- Template tests for the query hook, error normalization, data-table conversion and auth service.

## Deployment

Read `.agents/skills/app-deployment/SKILL.md` and the installed guide
(`node_modules/@microsoft/rayfin-guide/assets/docs/app-backend/deploy.md`) first.

```powershell
npx rayfin login
npx rayfin up
```

`rayfin up` builds and deploys the whole app (backend item + static site) to a Fabric workspace. On a first
deployment it asks whether to create a new workspace or select an existing one. Confirm the target
workspace before deploying, and do not add `--force`. The deployed site keeps `assetAccess: protected`,
so viewers sign in with Microsoft and need read access to the semantic model.

### Where the app is published

| Target | Workspace | Hosting URL |
|--------|-----------|-------------|
| **Production (shared link)** | `smart_device_analytics_WS` (`0989e84d-4c4c-41e6-9818-98a2b98f0d0a`) | https://magic-field-dd661265c3-brazilsouth.webapp.fabricapps.net |
| Development | `smart-device-20261221-175900699-ca24d41f` (created by `rayfin dev`) | https://glad-wood-7d1f7cb1dc-brazilsouth.webapp.fabricapps.net |

`rayfin/.deployments.json` records every target and the **active** one. A plain `npx rayfin up` deploys to
the active target, which is why an early `rayfin up` went to the development workspace and the app did not
appear in `smart_device_analytics_WS`. Always name the target explicitly:

```powershell
npx rayfin up -n --workspace-id 0989e84d-4c4c-41e6-9818-98a2b98f0d0a   # preview, changes nothing
npx rayfin up --workspace-id 0989e84d-4c4c-41e6-9818-98a2b98f0d0a      # deploy
```

In the workspace the app appears as an item named **smart-device** (type App backend); its hosting URL is
the link to share. Viewers must sign in with Microsoft and need at least read access to
`sm_smart_device_wh`. For a link that needs no sign-in at all, use Power BI **Publish to web** on a
Power BI report instead; Fabric Apps cannot be anonymous (decision D1).

The deploy result reports the `smartdevice` connector as `skipped: non-graphql-connector`. That is the
documented path for semantic-model connectors (they run DAX at request time and need no generated
GraphQL schema); confirm it by opening the published app and checking that the pages load data.

For promotion between dev/test/prod, Fabric Deployment Pipelines can move the built AppBackend item
between workspaces (see `app-backend/deployment-pipelines.md` in the guide).

## Suggested CI

No CI is configured. A minimal pipeline would run, on every pull request:

```text
npm ci --ignore-scripts
npm run typecheck
npm run build
npm run lint
npm test
npm run validate:visual   # accept status "incomplete" with failures == []
```

Deployment from CI can use `npx rayfin login --service-principal --client-id … --client-secret … --tenant …`
followed by `npx rayfin up`, with the secret stored in the CI system's secret store.

## Troubleshooting

| Symptom | Cause / fix |
|---------|-------------|
| `Assigning capacity … requires confirmation` when running `npm run dev` | First run creates a dev workspace; rerun with `npm run dev -- --yes` after confirming the capacity choice |
| A visual shows "Could not load data from the model" | The signed-in user lacks access to `sm_smart_device_wh`, or the session expired. Check `npx rayfin login status`; a `401 GroupNotAccessible` means missing workspace access |
| `query-schema` cannot resolve the connector | Check `npx rayfin connector list --json`; re-register with `npx rayfin connector add …` |
| A chart collapses to ~100 px | Its wrapper lost its fixed height; give the `QueryRegion` a height class and keep `containerRootClassName="h-full min-w-0"` on the visual |
| `EBADENGINE` warning on install | Node version outside the CLI's supported list; use Node 22 or 24 |
