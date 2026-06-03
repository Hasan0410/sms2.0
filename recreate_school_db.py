import psycopg

conn = psycopg.connect(
    dbname='postgres',
    user='postgres',
    password='123456',
    host='localhost',
    port='5432',
)
conn.autocommit = True
cur = conn.cursor()
cur.execute("SELECT 1 FROM pg_database WHERE datname = 'school_db'")
if cur.fetchone() is None:
    cur.execute("CREATE DATABASE school_db OWNER school_user")
    print('Created database school_db')
else:
    print('Database school_db already exists')
cur.close()
conn.close()
