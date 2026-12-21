import { KpiCard, useCssTheme } from '@microsoft/fabric-visuals';
import type { DataTable } from '@microsoft/fabric-visuals-core';
import type { ReactNode } from 'react';

import { cellByName, formatDateTime, formatOf } from '@/lib/report';

/** Page title block with the gold executive rule. */
export function PageHeader({
  eyebrow,
  title,
  description,
}: {
  eyebrow: string;
  title: string;
  description: string;
}) {
  return (
    <header className="flex flex-col gap-200">
      <p className="text-200 font-semibold uppercase tracking-widest text-gold">{eyebrow}</p>
      <h1 className="font-heading text-hero-800 leading-hero-800 font-semibold text-foreground">
        {title}
      </h1>
      <div className="h-100 w-16 rounded-full bg-gold" aria-hidden />
      <p className="max-w-3xl text-400 leading-400 text-muted-foreground">{description}</p>
    </header>
  );
}

/** A section label that groups visuals on a page. */
export function SectionLabel({ children }: { children: ReactNode }) {
  return (
    <h2 className="flex items-center gap-300 text-200 font-semibold uppercase tracking-widest text-muted-foreground">
      <span className="whitespace-nowrap">{children}</span>
      <span className="h-px flex-1 bg-border" aria-hidden />
    </h2>
  );
}

export interface KpiDefinition {
  column: string;
  title: string;
  subtitle: string;
  kind?: 'number' | 'datetime';
}

/** A responsive row of KPI cards read from a single-row query result. */
export function KpiStrip({ table, items }: { table: DataTable; items: readonly KpiDefinition[] }) {
  const theme = useCssTheme();
  return (
    <div className="grid grid-cols-1 gap-400 sm:grid-cols-2 xl:grid-cols-4">
      {items.map((item) => {
        const raw = cellByName(table, item.column);
        const metric =
          item.kind === 'datetime'
            ? { value: formatDateTime(raw) }
            : {
                value: typeof raw === 'number' ? raw : null,
                format: formatOf(table, item.column),
              };
        return (
          <KpiCard
            key={item.column}
            theme={theme}
            header={{ title: item.title, subtitle: item.subtitle }}
            callout={{ metric }}
            containerRootClassName="min-w-0"
            visualContainerCapabilities={{ allowCopyVisual: false }}
          />
        );
      })}
    </div>
  );
}
