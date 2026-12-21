import type { ColumnMetadataMap } from '@/lib/to-data-table';

import freshnessDax from './freshness.dax?raw';
import loadHistoryDax from './load-history.dax?raw';
import loadsByTableDax from './loads-by-table.dax?raw';
import recalledDevicesDax from './recalled-devices.dax?raw';

const COUNT_FORMAT = '#,0';
const DATETIME_FORMAT = 'mm/dd/yyyy hh:mm';

export const freshnessQuery = freshnessDax;
export const freshnessColumns: ColumnMetadataMap = {
  '[Ultima carga]': { name: 'UltimaCarga', displayName: 'Latest load', format: DATETIME_FORMAT },
  '[Total cargas]': { name: 'TotalCargas', displayName: 'Total loads', format: COUNT_FORMAT },
  '[Ultima ingesta]': { name: 'UltimaIngesta', displayName: 'Latest ingestion', format: DATETIME_FORMAT },
  '[Retirados]': { name: 'Retirados', displayName: 'Recalled', format: COUNT_FORMAT },
};

export const loadsByTableQuery = loadsByTableDax;
export const loadsByTableColumns: ColumnMetadataMap = {
  'log_cargas[tabla]': { name: 'Tabla', displayName: 'Table' },
  '[Cargas]': { name: 'Cargas', displayName: 'Loads', format: COUNT_FORMAT },
  '[Version]': { name: 'Version', displayName: 'Version', format: '0' },
  '[Ultima carga]': { name: 'UltimaCarga', displayName: 'Latest load', format: DATETIME_FORMAT },
};

/** Row-level log detail (latest 50 entries); counts are stored as text in the source. */
export const loadHistoryQuery = loadHistoryDax;
export const loadHistoryColumns: ColumnMetadataMap = {
  '[Fecha]': { name: 'Fecha', displayName: 'Date', format: DATETIME_FORMAT },
  '[Tabla]': { name: 'Tabla', displayName: 'Table' },
  '[Operacion]': { name: 'Operacion', displayName: 'Operation' },
  '[Version]': { name: 'Version', displayName: 'Version', format: '0' },
  '[Insertadas]': { name: 'Insertadas', displayName: 'Inserted' },
  '[Actualizadas]': { name: 'Actualizadas', displayName: 'Updated' },
  '[Filas escritas]': { name: 'FilasEscritas', displayName: 'Rows written' },
};

export const recalledDevicesQuery = recalledDevicesDax;
/** `[Registros]` is a grouping helper (always 1 per device) and is not displayed. */
export const recalledDevicesHiddenColumns = ['[Registros]'];
export const recalledDevicesColumns: ColumnMetadataMap = {
  'fact_device[Device_ID]': { name: 'DeviceId', displayName: 'Device ID', format: '0' },
  'dim_brand[brand]': { name: 'Marca', displayName: 'Brand' },
  'dim_model[Model]': { name: 'Modelo', displayName: 'Model' },
  'fact_device[Status_updated]': { name: 'EstadoActualizado', displayName: 'Status updated', format: DATETIME_FORMAT },
};
