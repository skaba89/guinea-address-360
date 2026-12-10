BEGIN;
CREATE TABLE geo.commune_capture (
 id uuid PRIMARY KEY,
 commune_id uuid NOT NULL REFERENCES geo.territory(id),
 position geometry(Point,4326) NOT NULL,
 CHECK (NOT ST_IsEmpty(position) AND ST_X(position) BETWEEN -180 AND 180 AND ST_Y(position) BETWEEN -90 AND 90)
);
ALTER TABLE geo.commune_capture ENABLE ROW LEVEL SECURITY;
ALTER TABLE geo.commune_capture FORCE ROW LEVEL SECURITY;
CREATE POLICY commune_scope ON geo.commune_capture
 USING (commune_id::text = current_setting('ga360.commune_id',true))
 WITH CHECK (commune_id::text = current_setting('ga360.commune_id',true));
COMMIT;
