BEGIN;
CREATE TABLE geo.review_submission(address_id uuid PRIMARY KEY REFERENCES geo.address(id),commune_id uuid NOT NULL REFERENCES geo.territory(id),submitted_by uuid NOT NULL REFERENCES identity.account(id));
ALTER TABLE geo.review_submission ENABLE ROW LEVEL SECURITY;
ALTER TABLE geo.review_submission FORCE ROW LEVEL SECURITY;
CREATE POLICY submission_scope ON geo.review_submission USING (commune_id::text=current_setting('ga360.commune_id',true)) WITH CHECK (commune_id::text=current_setting('ga360.commune_id',true));
COMMIT;
