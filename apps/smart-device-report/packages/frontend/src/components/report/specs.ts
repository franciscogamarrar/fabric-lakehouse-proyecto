import type { VisualizationSpec } from '@microsoft/fabric-visuals';

import devicesByCategory from '@/queries/executive/devices-by-category.json';
import devicesByStatus from '@/queries/executive/devices-by-status.json';
import devicesByYear from '@/queries/executive/devices-by-year.json';
import loadsByTable from '@/queries/operations/loads-by-table.json';
import topBrands from '@/queries/portfolio/top-brands.json';
import topPlatforms from '@/queries/portfolio/top-platforms.json';

// Static Vega-Lite specs live beside their DAX so `npm run validate:visual` checks them.
export const devicesByYearSpec = devicesByYear as VisualizationSpec;
export const devicesByStatusSpec = devicesByStatus as VisualizationSpec;
export const devicesByCategorySpec = devicesByCategory as VisualizationSpec;
export const topBrandsSpec = topBrands as VisualizationSpec;
export const topPlatformsSpec = topPlatforms as VisualizationSpec;
export const loadsByTableSpec = loadsByTable as VisualizationSpec;
