import type { ColumnMetadataMap } from '@/lib/to-data-table';

import devicesByCategoryDax from './devices-by-category.dax?raw';
import devicesByStatusDax from './devices-by-status.dax?raw';
import devicesByYearDax from './devices-by-year.dax?raw';
import kpisDax from './kpis.dax?raw';

const COUNT_FORMAT = '#,0';

export const kpisQuery = kpisDax;
export const kpisColumns: ColumnMetadataMap = {
  '[Dispositivos]': { name: 'Dispositivos', displayName: 'Devices', format: COUNT_FORMAT },
  '[Marcas]': { name: 'Marcas', displayName: 'Brands', format: COUNT_FORMAT },
  '[Modelos]': { name: 'Modelos', displayName: 'Models', format: COUNT_FORMAT },
  '[Plataformas]': { name: 'Plataformas', displayName: 'Platforms', format: COUNT_FORMAT },
};

export const devicesByYearQuery = devicesByYearDax;
export const devicesByYearColumns: ColumnMetadataMap = {
  'dim_date[anio]': { name: 'Anio', displayName: 'Launch year' },
  '[Dispositivos]': { name: 'Dispositivos', displayName: 'Devices', format: COUNT_FORMAT },
};

export const devicesByStatusQuery = devicesByStatusDax;
export const devicesByStatusColumns: ColumnMetadataMap = {
  'fact_device[Status]': { name: 'Estado', displayName: 'Status' },
  '[Dispositivos]': { name: 'Dispositivos', displayName: 'Devices', format: COUNT_FORMAT },
};

export const devicesByCategoryQuery = devicesByCategoryDax;
export const devicesByCategoryColumns: ColumnMetadataMap = {
  'dim_category[Device_Category]': { name: 'Categoria', displayName: 'Category' },
  '[Dispositivos]': { name: 'Dispositivos', displayName: 'Devices', format: COUNT_FORMAT },
};
