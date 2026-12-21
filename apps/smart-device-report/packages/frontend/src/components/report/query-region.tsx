import type { DataTable } from '@microsoft/fabric-visuals-core';
import { AlertTriangle, RotateCcw } from 'lucide-react';
import type { ReactNode } from 'react';

import { useSemanticModelQuery } from '@/hooks/use-semantic-model-query';
import { SMART_DEVICE_CONNECTION } from '@/lib/report';
import { toDataTable, type ColumnMetadataMap } from '@/lib/to-data-table';
import { cn } from '@/lib/utils';

interface QueryRegionProps {
  query: string;
  columns: ColumnMetadataMap;
  /** Title shown while loading, on error and when empty. */
  title: string;
  /** Sizing/placement classes shared by every state so the layout never shifts. */
  className?: string;
  /** Wrapper classes for the loaded content; defaults to className. Pass '' for natural height. */
  contentClassName?: string;
  /** Rendered only for a successful, non-empty result. */
  children: (table: DataTable) => ReactNode;
}

/**
 * Runs one validated DAX query against sm_smart_device_wh and renders loading,
 * error, empty or the visual. Every state keeps the same footprint.
 */
export function QueryRegion({ query, columns, title, className, contentClassName, children }: QueryRegionProps) {
  const { data, isLoading, error, refetch } = useSemanticModelQuery({
    connection: SMART_DEVICE_CONNECTION,
    query,
  });

  if (error || data?.status === 'error') {
    return (
      <StateFrame title={title} className={className}>
        <div role="alert" className="flex flex-col items-center gap-300 text-center">
          <AlertTriangle className="icon-size-400 text-destructive" aria-hidden />
          <p className="max-w-sm text-300 text-muted-foreground">
            Could not load data from the model. Check your access to the
            workspace and try again.
          </p>
          <button
            type="button"
            onClick={() => void refetch()}
            className="inline-flex items-center gap-200 rounded-lg border bg-card px-300 py-200 text-300 font-semibold hover:bg-accent focus-visible:outline-2 focus-visible:outline-ring"
          >
            <RotateCcw className="icon-size-200" aria-hidden />
            Retry
          </button>
        </div>
      </StateFrame>
    );
  }

  if (isLoading || data?.status !== 'success') {
    return (
      <StateFrame title={title} className={className} busy>
        <div className="flex w-full flex-col gap-300" aria-hidden>
          <div className="h-300 w-2/3 animate-pulse rounded-md bg-muted" />
          <div className="h-300 w-1/2 animate-pulse rounded-md bg-muted" />
          <div className="h-300 w-3/4 animate-pulse rounded-md bg-muted" />
        </div>
        <span className="sr-only">Loading {title}…</span>
      </StateFrame>
    );
  }

  const table = toDataTable(data.table, columns);
  if (table.rows.length === 0) {
    return (
      <StateFrame title={title} className={className}>
        <p className="text-300 text-muted-foreground">No data available.</p>
      </StateFrame>
    );
  }

  // A definite-height wrapper: visuals fill it (h-full) and cannot collapse or overflow.
  return <div className={cn('min-w-0', contentClassName ?? className)}>{children(table)}</div>;
}

function StateFrame({
  title,
  className,
  busy,
  children,
}: {
  title: string;
  className?: string;
  busy?: boolean;
  children: ReactNode;
}) {
  return (
    <section
      aria-busy={busy}
      aria-label={title}
      className={cn('flex min-w-0 flex-col rounded-xl border bg-card p-400', className)}
    >
      <h3 className="truncate text-300 font-semibold text-card-foreground">{title}</h3>
      <div className="flex flex-1 items-center justify-center py-400">{children}</div>
    </section>
  );
}

