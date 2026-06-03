import psycopg

conn = psycopg.connect(
    dbname='postgres',
    user='postgres',
    password='123456',
    host='localhost',
    port='5432',
)
cur = conn.cursor()
cur.execute('SELECT datname FROM pg_database ORDER BY datname')
dbs = [row[0] for row in cur.fetchall()]
print(dbs)
cur.close()
conn.close()
