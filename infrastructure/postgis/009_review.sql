BEGIN;
CREATE TABLE geo.review_decision (
 id uuid PRIMARY KEY,
 address_id uuid NOT NULL UNIQUE REFERENCES geo.address(id),
 commune_id uuid NOT NULL REFERENCES geo.territory(id),
 submitted_by uuid NOT NULL,
 reviewer uuid NOT NULL,
 decision text NOT NULL CHECK(decision IN ('approved_internal','rejected')),
 reason text NOT NULL CHECK(length(trim(reason))>0),
 reviewed_at timestamptz NOT NULL,
 CHECK(submitted_by<>reviewer)
);
ALTER TABLE geo.review_decision ENABLE ROW LEVEL SECURITY;
ALTER TABLE geo.review_decision FORCE ROW LEVEL SECURITY;
CREATE POLICY review_scope ON geo.review_decision USING (commune_id::text=current_setting('ga360.commune_id',true)) WITH CHECK (commune_id::text=current_setting('ga360.commune_id',true));
COMMIT;
