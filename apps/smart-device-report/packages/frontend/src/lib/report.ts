import type { DataTable } from '@microsoft/fabric-visuals-core';

/** Connector name registered in `rayfin/rayfin.yml` for sm_smart_device_wh. */
export const SMART_DEVICE_CONNECTION = 'smartdevice';

/** Reads one cell from a converted table by its bracket-free column alias. */
export function cellByName(table: DataTable, columnName: string, rowIndex = 0): unknown {
  const index = table.columns.findIndex((column) => column.name === columnName);
  if (index < 0) return null;
  return table.rows[rowIndex]?.[index] ?? null;
}

/** Returns the column's model format, if any. */
export function formatOf(table: DataTable, columnName: string): string | undefined {
  return table.columns.find((column) => column.name === columnName)?.format;
}

/**
 * Parses the connector's wall-clock datetime (`2026-12-01T02:37:11.000`)
 * without shifting it through the browser's time zone.
 */
function parseWallClock(value: string): Date | null {
  const match = /^(\d{4})-(\d{2})-(\d{2})(?:T(\d{2}):(\d{2}))?/.exec(value);
  if (!match) return null;
  const [, y, m, d, hh = '0', mm = '0'] = match;
  return new Date(Number(y), Number(m) - 1, Number(d), Number(hh), Number(mm));
}

const dateTimeFormatter = new Intl.DateTimeFormat('en-US', {
  day: '2-digit',
  month: 'short',
  year: 'numeric',
  hour: '2-digit',
  minute: '2-digit',
});

/** Formats a source datetime for display; a missing value shows an em dash. */
export function formatDateTime(value: unknown): string {
  if (typeof value !== 'string') return '—';
  const date = parseWallClock(value);
  return date ? dateTimeFormatter.format(date) : '—';
}

/** Copies a table, replacing blank values in one column with a readable label. */
export function labelBlanks(table: DataTable, columnName: string, label: string): DataTable {
  const index = table.columns.findIndex((column) => column.name === columnName);
  if (index < 0) return table;
  return {
    columns: table.columns,
    rows: table.rows.map((row) => {
      const value = row[index];
      if (value !== null && value !== undefined && value !== '') return row;
      const copy = [...row];
      copy[index] = label;
      return copy;
    }),
  };
}

/** Copies a table without the named raw columns (by converted alias). */
export function withoutColumns(table: DataTable, columnNames: readonly string[]): DataTable {
  const keep = table.columns
    .map((column, index) => ({ column, index }))
    .filter(({ column }) => !columnNames.includes(column.name));
  return {
    columns: keep.map(({ column }) => column),
    rows: table.rows.map((row) => keep.map(({ index }) => row[index])),
  };
}

/** Sums a numeric column; non-numeric cells are ignored. */
export function sumColumn(table: DataTable, columnName: string): number {
  const index = table.columns.findIndex((column) => column.name === columnName);
  if (index < 0) return 0;
  return table.rows.reduce<number>((total, row) => {
    const value = row[index];
    return typeof value === 'number' ? total + value : total;
  }, 0);
}
