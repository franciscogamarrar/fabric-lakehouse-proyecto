import type { ColumnMetadataMap } from '@/lib/to-data-table';

import brandDetailDax from './brand-detail.dax?raw';
import topBrandsDax from './top-brands.dax?raw';
import topPlatformsDax from './top-platforms.dax?raw';

const COUNT_FORMAT = '#,0';

export const topBrandsQuery = topBrandsDax;
export const topBrandsColumns: ColumnMetadataMap = {
  'dim_brand[brand]': { name: 'Marca', displayName: 'Brand' },
  '[Dispositivos]': { name: 'Dispositivos', displayName: 'Devices', format: COUNT_FORMAT },
};

export const topPlatformsQuery = topPlatformsDax;
export const topPlatformsColumns: ColumnMetadataMap = {
  'dim_oprating_system[platform]': { name: 'Plataforma', displayName: 'Platform' },
  '[Dispositivos]': { name: 'Dispositivos', displayName: 'Devices', format: COUNT_FORMAT },
};

export const brandDetailQuery = brandDetailDax;
export const brandDetailColumns: ColumnMetadataMap = {
  'dim_brand[brand]': { name: 'Marca', displayName: 'Brand' },
  'dim_brand[manufacturer]': { name: 'Fabricante', displayName: 'Manufacturer' },
  // Device counts are additive across the fetched brands, so the grid can total them.
  // Distinct model counts are not additive and get no total.
  '[Dispositivos]': { name: 'Dispositivos', displayName: 'Devices', format: COUNT_FORMAT, defaultAggregation: 'sum' },
  '[Modelos]': { name: 'Modelos', displayName: 'Models', format: COUNT_FORMAT },
  '[Activos]': { name: 'Activos', displayName: 'Active', format: COUNT_FORMAT, defaultAggregation: 'sum' },
  '[Ultimo lanzamiento]': { name: 'UltimoLanzamiento', displayName: 'Latest launch', format: 'mm/dd/yyyy' },
};
