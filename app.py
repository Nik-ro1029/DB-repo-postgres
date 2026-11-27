import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    database=os.environ["DB_NAME"],
    host=os.environ["DB_HOST"],
    port=os.environ["DB_PORT"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
)

cur = conn.cursor()


cur.execute('''CREATE TABLE IF NOT EXISTS users
      (ID SERIAL PRIMARY KEY     NOT NULL,
      NAME           TEXT    NOT NULL,
      EMAIL            TEXT     NOT NULL,
      PASSWORD        TEXT     NOT NULL);''')

# insert data into the table
cur.execute("INSERT INTO users (NAME, EMAIL, PASSWORD) VALUES (%s, %s, %s)", ("sathya", "sathya@example.com", "password123"))
cur.execute("INSERT INTO users (NAME, EMAIL, PASSWORD) VALUES (%s, %s, %s)", ("Anagha", "anagha@example.com", "password456"))
cur.execute("INSERT INTO users (NAME, EMAIL, PASSWORD) VALUES (%s, %s, %s)", ("Aadhya", "aadhya@example.com", "password789"))
conn.commit()  
conn.close() 
