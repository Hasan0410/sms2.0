import psycopg

conn = psycopg.connect(
    dbname='school_db',
    user='school_user',
    password='123456',
    host='localhost',
    port='5432',
)
conn.autocommit = True
cur = conn.cursor()
cur.execute(
    """
    INSERT INTO students (name, roll_no, email, phone, created_at)
    VALUES
      (%s, %s, %s, %s, NOW()),
      (%s, %s, %s, %s, NOW()),
      (%s, %s, %s, %s, NOW())
    ON CONFLICT DO NOTHING
    """,
    (
        'Hassan Ali', 'CS101', 'hassan101@example.com', '03001234567',
        'Ahmed Khan', 'CS102', 'ahmed102@example.com', '03111234567',
        'Sara Noor', 'CS103', 'sara103@example.com', '03221234567',
    ),
)
cur.execute('SELECT COUNT(*) FROM students')
count = cur.fetchone()[0]
cur.close()
conn.close()
print('INSERTED INTO school_db students, total count:', count)
