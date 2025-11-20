import psycopg2
import os 
from dotenv import load_dotenv

load_dotenv()

DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")  
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

conn = psycopg2.connect(
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT)

cur = conn.cursor()
cur.execute("""
    create table if not exists users (
    id serial primary key,
    first_name varchar(50),
    last_name varchar(50)
    );
    """)

cur.execute("""
            insert into users (first_name, last_name) values ('John', 'Appleseed')
            on conflict do nothing;
            """)

cur.execute("select * from users;")

rows = cur.fetchall()
for row in rows:
    print(row)


conn.commit()
cur.close()
conn.close()