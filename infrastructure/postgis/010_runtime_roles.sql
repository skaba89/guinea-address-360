BEGIN;
CREATE ROLE ga360_identity NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE ROLE ga360_municipal NOLOGIN NOSUPERUSER NOBYPASSRLS;
GRANT USAGE ON SCHEMA identity TO ga360_identity;
GRANT SELECT ON identity.account TO ga360_identity;
GRANT SELECT,INSERT,UPDATE ON identity.session TO ga360_identity;
GRANT USAGE ON SCHEMA geo TO ga360_municipal;
GRANT SELECT,INSERT ON geo.commune_capture,geo.review_decision TO ga360_municipal;
COMMIT;
