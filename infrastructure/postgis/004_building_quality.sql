CREATE OR REPLACE VIEW geo.building_quality AS
SELECT id, territory_id,
 CASE WHEN footprint IS NULL THEN 'missing'
 WHEN ST_IsEmpty(footprint) THEN 'empty'
 WHEN NOT ST_IsValid(footprint) THEN 'invalid'
 WHEN ST_Area(footprint::geography) <= 0 THEN 'zero_area'
 ELSE 'geometry_valid' END AS quality_status
FROM geo.building;
