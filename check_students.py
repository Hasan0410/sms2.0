import psycopg

conn = psycopg.connect(
    dbname='school_db',
    user='school_user',
    password='123456',
    host='localhost',
    port='5432',
)
cur = conn.cursor()
cur.execute(
    "SELECT id, name, roll_no, email, phone, created_at FROM students WHERE roll_no IN ('CS101','CS102','CS103') ORDER BY roll_no"
)
rows = cur.fetchall()
for row in rows:
    print(row)
cur.close()
conn.close()
