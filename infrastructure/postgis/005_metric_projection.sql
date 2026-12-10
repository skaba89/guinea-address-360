CREATE OR REPLACE FUNCTION geo.metric_projection(road geometry, entrance geometry)
RETURNS TABLE(distance_m double precision, offset_m double precision)
LANGUAGE sql STABLE STRICT AS $$
 SELECT ST_Length(ST_LineSubstring(road,0,ST_LineLocatePoint(road,entrance))::geography),
 ST_Distance(road::geography,entrance::geography)
 WHERE ST_SRID(road)=4326 AND ST_SRID(entrance)=4326
 AND GeometryType(road)='LINESTRING' AND GeometryType(entrance)='POINT'
 AND NOT ST_IsEmpty(road) AND NOT ST_IsEmpty(entrance);
$$;
