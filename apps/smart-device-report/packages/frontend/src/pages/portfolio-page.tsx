import { DataGrid } from '@microsoft/fabric-datagrid';
import { VegaVisual, useCssTheme } from '@microsoft/fabric-visuals';

import { PageHeader, SectionLabel } from '@/components/report/layout';
import { QueryRegion } from '@/components/report/query-region';
import { topBrandsSpec, topPlatformsSpec } from '@/components/report/specs';
import {
  brandDetailColumns,
  brandDetailQuery,
  topBrandsColumns,
  topBrandsQuery,
  topPlatformsColumns,
  topPlatformsQuery,
} from '@/queries/portfolio';

export function PortfolioPage() {
  const theme = useCssTheme();

  return (
    <div className="flex flex-col gap-800">
      <PageHeader
        eyebrow="02 · Portfolio"
        title="Brands and platforms"
        description="Who dominates the catalog and which operating systems it runs on. Use the table to compare brands and sort by any column."
      />

      <section className="flex flex-col gap-400">
        <SectionLabel>Concentration</SectionLabel>
        <div className="grid grid-cols-1 gap-400 xl:grid-cols-2">
          <QueryRegion query={topBrandsQuery} columns={topBrandsColumns} title="Top 15 brands" className="h-128">
            {(table) => (
              <VegaVisual
                spec={topBrandsSpec}
                data={table}
                theme={theme}
                header={{ title: 'Top 15 brands', subtitle: 'Devices by brand' }}
                containerRootClassName="h-full min-w-0"
              />
            )}
          </QueryRegion>
          <QueryRegion
            query={topPlatformsQuery}
            columns={topPlatformsColumns}
            title="Top 10 platforms"
            className="h-128"
          >
            {(table) => (
              <VegaVisual
                spec={topPlatformsSpec}
                data={table}
                theme={theme}
                header={{ title: 'Top 10 platforms', subtitle: 'Devices by operating system' }}
                containerRootClassName="h-full min-w-0"
              />
            )}
          </QueryRegion>
        </div>
      </section>

      <section className="flex flex-col gap-400">
        <SectionLabel>Brand detail</SectionLabel>
        <QueryRegion
          query={brandDetailQuery}
          columns={brandDetailColumns}
          title="Top 100 brands"
          className="h-128"
        >
          {(table) => (
            <DataGrid
              data={table}
              theme={theme}
              header={{
                title: 'Top 100 brands',
                subtitle: 'Devices, models, active devices and latest launch',
              }}
              grandTotals={{ position: 'bottom' }}
              containerRootClassName="h-full min-w-0"
            />
          )}
        </QueryRegion>
      </section>
    </div>
  );
}
