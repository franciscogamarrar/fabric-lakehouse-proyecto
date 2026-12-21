import { DataGrid } from '@microsoft/fabric-datagrid';
import { VegaVisual, useCssTheme } from '@microsoft/fabric-visuals';

import { KpiStrip, PageHeader, SectionLabel } from '@/components/report/layout';
import { QueryRegion } from '@/components/report/query-region';
import { loadsByTableSpec } from '@/components/report/specs';
import { withoutColumns } from '@/lib/report';
import {
  freshnessColumns,
  freshnessQuery,
  loadHistoryColumns,
  loadHistoryQuery,
  loadsByTableColumns,
  loadsByTableQuery,
  recalledDevicesColumns,
  recalledDevicesHiddenColumns,
  recalledDevicesQuery,
} from '@/queries/operations';

export function OperationsPage() {
  const theme = useCssTheme();

  return (
    <div className="flex flex-col gap-800">
      <PageHeader
        eyebrow="03 · Operations"
        title="Data health and alerts"
        description="Freshness of lakehouse loads, activity by table and recalled devices that need follow-up."
      />

      <section className="flex flex-col gap-400">
        <SectionLabel>Data freshness</SectionLabel>
        <QueryRegion query={freshnessQuery} columns={freshnessColumns} title="Data freshness" className="h-40" contentClassName="">
          {(table) => (
            <KpiStrip
              table={table}
              items={[
                { column: 'UltimaCarga', title: 'Latest load', subtitle: 'Most recent load log entry', kind: 'datetime' },
                { column: 'TotalCargas', title: 'Logged loads', subtitle: 'Entries in the load log' },
                { column: 'UltimaIngesta', title: 'Latest ingestion', subtitle: 'Device ingestion date', kind: 'datetime' },
                { column: 'Retirados', title: 'Recalled devices', subtitle: 'Status “Recalled”' },
              ]}
            />
          )}
        </QueryRegion>
      </section>

      <section className="flex flex-col gap-400">
        <SectionLabel>Load activity</SectionLabel>
        <div className="grid grid-cols-1 gap-400 xl:grid-cols-5">
          <QueryRegion
            query={loadsByTableQuery}
            columns={loadsByTableColumns}
            title="Loads by table"
            className="h-96 xl:col-span-2"
          >
            {(table) => (
              <VegaVisual
                spec={loadsByTableSpec}
                data={table}
                theme={theme}
                header={{ title: 'Loads by table', subtitle: 'Number of log entries' }}
                containerRootClassName="h-full min-w-0"
              />
            )}
          </QueryRegion>
          <QueryRegion
            query={loadHistoryQuery}
            columns={loadHistoryColumns}
            title="Load history"
            className="h-96 xl:col-span-3"
          >
            {(table) => (
              <DataGrid
                data={table}
                theme={theme}
                header={{ title: 'Load history', subtitle: 'Latest 50 entries, most recent first' }}
                containerRootClassName="h-full min-w-0"
              />
            )}
          </QueryRegion>
        </div>
      </section>

      <section className="flex flex-col gap-400">
        <SectionLabel>Alerts</SectionLabel>
        <QueryRegion
          query={recalledDevicesQuery}
          columns={recalledDevicesColumns}
          title="Recalled devices"
          className="h-96"
        >
          {(table) => (
            <DataGrid
              data={withoutColumns(table, recalledDevicesHiddenColumns)}
              theme={theme}
              header={{
                title: 'Recalled devices',
                subtitle: 'Status “Recalled”, by most recent update date',
              }}
              containerRootClassName="h-full min-w-0"
            />
          )}
        </QueryRegion>
      </section>
    </div>
  );
}
