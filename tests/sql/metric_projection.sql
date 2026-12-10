DO $$ DECLARE d double precision; o double precision; BEGIN
 SELECT distance_m,offset_m INTO d,o FROM geo.metric_projection(ST_GeomFromText('LINESTRING(0 0,0.002 0)',4326),ST_GeomFromText('POINT(0.001 0)',4326));
 IF d IS NULL OR d NOT BETWEEN 110 AND 112 OR o IS NULL OR o>0.01 THEN RAISE EXCEPTION 'projection failed'; END IF;
END $$;
