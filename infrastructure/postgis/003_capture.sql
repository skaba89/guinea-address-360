BEGIN;
CREATE TABLE geo.demo_capture (
 id uuid PRIMARY KEY,
 position geometry(Point,4326) NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 CHECK (NOT ST_IsEmpty(position) AND ST_X(position) BETWEEN -180 AND 180 AND ST_Y(position) BETWEEN -90 AND 90)
);
COMMIT;
