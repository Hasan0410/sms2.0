import psycopg

PG_ADMIN_USER = "postgres"
PG_ADMIN_PASSWORD = "123456"
PG_HOST = "localhost"
PG_PORT = "5432"
PG_DB = "postgres"
PROJECT_DB = "school_db"
PROJECT_USER = "school_user"
PROJECT_PASSWORD = "123456"

conn = psycopg.connect(
    dbname=PG_DB,
    user=PG_ADMIN_USER,
    password=PG_ADMIN_PASSWORD,
    host=PG_HOST,
    port=PG_PORT,
)
conn.autocommit = True
cur = conn.cursor()
cur.execute("SELECT 1 FROM pg_roles WHERE rolname = %s", (PROJECT_USER,))
if cur.fetchone() is None:
    cur.execute(f"CREATE USER {PROJECT_USER} WITH PASSWORD '{PROJECT_PASSWORD}'")
else:
    cur.execute(f"ALTER USER {PROJECT_USER} WITH PASSWORD '{PROJECT_PASSWORD}'")
cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (PROJECT_DB,))
if cur.fetchone() is None:
    cur.execute(f"CREATE DATABASE {PROJECT_DB} OWNER {PROJECT_USER}")
cur.execute(f"GRANT ALL PRIVILEGES ON DATABASE {PROJECT_DB} TO {PROJECT_USER}")
cur.close()
conn.close()

conn2 = psycopg.connect(
    dbname=PROJECT_DB,
    user=PROJECT_USER,
    password=PROJECT_PASSWORD,
    host=PG_HOST,
    port=PG_PORT,
)
conn2.close()
print("OK_USER_DB")
print("OK_SCHOOL_USER_CONNECT")
