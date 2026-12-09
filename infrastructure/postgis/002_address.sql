BEGIN;
CREATE TABLE geo.address (
 id uuid PRIMARY KEY,
 entrance_id uuid NOT NULL UNIQUE REFERENCES geo.entrance(id),
 road_id uuid NOT NULL REFERENCES geo.road(id),
 number integer NOT NULL CHECK (number > 0),
 suffix text NOT NULL DEFAULT '' CHECK (suffix ~ '^[A-Z]{0,3}$'),
 side text NOT NULL CHECK (side IN ('left','right')),
 status text NOT NULL DEFAULT 'draft' CHECK (status IN ('draft','pending_review','rejected')),
 created_at timestamptz NOT NULL DEFAULT now(),
 CHECK ((side='left' AND number%2=1) OR (side='right' AND number%2=0)),
 UNIQUE(road_id,number,suffix)
);
COMMIT;
