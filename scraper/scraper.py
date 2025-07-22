import requests
from bs4 import BeautifulSoup
import psycopg2
import json
import time

PUZZLE_ID = 77053
URL = f"https://www.nonograms.org/nonograms/i/{PUZZLE_ID}"



print(f"URL: {URL}")

print("trying to connect to database.")
conn = psycopg2.connect(
  dbname = "nonograms",
  user = open("/run/secrets/db_user").read().strip(),
  password = open("/run/secrets/db_password").read().strip(),
  host = "db",
  port = "5432"
)

cur = conn.cursor()

cur.execute("""
            SELECT table_name FROM information_schema.tables
            WHERE table_schema = 'public'
""")

print("Tables in database:")
for row in cur.fetchall():
  print(f"- {row[0]}")

cur.close()
conn.close()
