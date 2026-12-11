import os
import psycopg
from psycopg import sql

def provision(conn,name,group,password):
    if group not in ("ga360_identity","ga360_municipal") or len(password)<24: raise ValueError("Invalid provisioning")
    with conn.cursor() as cur:
        cur.execute("SELECT 1 FROM pg_roles WHERE rolname=%s",(name,))
        if cur.fetchone(): raise ValueError("Role exists; rotate separately")
        cur.execute(sql.SQL("CREATE ROLE {} LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE PASSWORD {}").format(sql.Identifier(name),sql.Literal(password)))
        cur.execute(sql.SQL("GRANT {} TO {}").format(sql.Identifier(group),sql.Identifier(name)))
if __name__=="__main__":
    with psycopg.connect(os.environ["GA360_ADMIN_DSN"]) as conn:
        for name,group,key in [("ga360_identity_login","ga360_identity","GA360_IDENTITY_PASSWORD"),("ga360_municipal_login","ga360_municipal","GA360_MUNICIPAL_PASSWORD")]:
            provision(conn,name,group,os.environ[key])
