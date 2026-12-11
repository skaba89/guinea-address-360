# Runtime REC
Migrations 004–010 require a fresh initialized volume or explicit operator migration on existing databases. Create separate LOGIN roles with external secrets and grant membership in ga360_identity / ga360_municipal. Do not grant superuser or BYPASSRLS. No production migration performed. Identity login uses GA360_IDENTITY_DATABASE_URL; existing demo API remains isolated.
