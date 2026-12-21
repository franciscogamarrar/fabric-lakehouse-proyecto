import { VegaVisual, useCssTheme } from '@microsoft/fabric-visuals';

import { KpiStrip, PageHeader, SectionLabel } from '@/components/report/layout';
import { QueryRegion } from '@/components/report/query-region';
import {
  devicesByCategorySpec,
  devicesByStatusSpec,
  devicesByYearSpec,
} from '@/components/report/specs';
import { labelBlanks } from '@/lib/report';
import {
  devicesByCategoryColumns,
  devicesByCategoryQuery,
  devicesByStatusColumns,
  devicesByStatusQuery,
  devicesByYearColumns,
  devicesByYearQuery,
  kpisColumns,
  kpisQuery,
} from '@/queries/executive';

export function ExecutivePage() {
  const theme = useCssTheme();

  return (
    <div className="flex flex-col gap-800">
      <PageHeader
        eyebrow="01 · Executive summary"
        title="Portfolio overview"
        description="Size of the device catalog, launch trends and portfolio health in a single view."
      />

      <section className="flex flex-col gap-400">
        <SectionLabel>Key indicators</SectionLabel>
        <QueryRegion query={kpisQuery} columns={kpisColumns} title="Key indicators" className="h-40" contentClassName="">
          {(table) => (
            <KpiStrip
              table={table}
              items={[
                { column: 'Dispositivos', title: 'Devices', subtitle: 'Unique devices, latest load' },
                { column: 'Marcas', title: 'Brands', subtitle: 'Distinct brands' },
                { column: 'Modelos', title: 'Models', subtitle: 'Distinct models' },
                { column: 'Plataformas', title: 'Platforms', subtitle: 'Distinct operating systems' },
              ]}
            />
          )}
        </QueryRegion>
      </section>

      <section className="flex flex-col gap-400">
        <SectionLabel>Trend and status</SectionLabel>
        <div className="grid grid-cols-1 gap-400 xl:grid-cols-5">
          <QueryRegion
            query={devicesByYearQuery}
            columns={devicesByYearColumns}
            title="Launches by year"
            className="h-96 xl:col-span-3"
          >
            {(table) => (
              <VegaVisual
                spec={devicesByYearSpec}
                data={table}
                theme={theme}
                header={{ title: 'Launches by year', subtitle: 'Devices by announcement date' }}
                containerRootClassName="h-full min-w-0"
              />
            )}
          </QueryRegion>
          <QueryRegion
            query={devicesByStatusQuery}
            columns={devicesByStatusColumns}
            title="Portfolio status"
            className="h-96 xl:col-span-2"
          >
            {(table) => (
              <VegaVisual
                spec={devicesByStatusSpec}
                data={table}
                theme={theme}
                header={{ title: 'Portfolio status', subtitle: 'Devices by status' }}
                containerRootClassName="h-full min-w-0"
              />
            )}
          </QueryRegion>
        </div>
      </section>

      <section className="flex flex-col gap-400">
        <SectionLabel>Composition</SectionLabel>
        <QueryRegion
          query={devicesByCategoryQuery}
          columns={devicesByCategoryColumns}
          title="Devices by category"
          className="h-112"
        >
          {(table) => (
            <VegaVisual
              spec={devicesByCategorySpec}
              data={labelBlanks(table, 'Categoria', 'Uncategorized')}
              theme={theme}
              header={{
                title: 'Devices by category',
                subtitle: '“Uncategorized” groups records with no category in the model',
              }}
              containerRootClassName="h-full min-w-0"
            />
          )}
        </QueryRegion>
      </section>
    </div>
  );
}
