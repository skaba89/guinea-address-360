CREATE OR REPLACE FUNCTION geo.road_candidates(p_entrance uuid,p_radius double precision DEFAULT 50)
RETURNS TABLE(road_id uuid,distance_m double precision)
LANGUAGE sql STABLE AS $$
 SELECT r.id,ST_Distance(r.centerline::geography,e.position::geography)
 FROM geo.entrance e JOIN geo.building b ON b.id=e.building_id
 JOIN geo.road r ON r.territory_id=b.territory_id
 WHERE e.id=p_entrance AND p_radius BETWEEN 0 AND 200
 AND ST_DWithin(r.centerline::geography,e.position::geography,p_radius)
 ORDER BY 2,1 LIMIT 5;
$$;
