BEGIN;
CREATE SCHEMA IF NOT EXISTS identity;
CREATE TABLE identity.account(id uuid PRIMARY KEY, login text UNIQUE NOT NULL, password_digest text NOT NULL, commune_id uuid NOT NULL REFERENCES geo.territory(id), role text NOT NULL CHECK(role IN ('agent','reviewer','municipal_admin')), active boolean NOT NULL DEFAULT true);
CREATE TABLE identity.session(digest text PRIMARY KEY CHECK(length(digest)=64), user_id uuid NOT NULL REFERENCES identity.account(id), expires_at timestamptz NOT NULL, revoked boolean NOT NULL DEFAULT false);
COMMIT;
