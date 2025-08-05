import requests
from bs4 import BeautifulSoup
import psycopg2
import json
import time
import os

PUZZLE_ID = 77053
URL = f"https://www.nonograms.org/nonograms/i/{PUZZLE_ID}"

secrets_path = os.getenv("SECRETS_PATH", "secrets")
file_ending = ".txt" if secrets_path == "secrets" else ""
dbname = os.getenv("POSTGRES_DB", "nonograms")

for item in os.listdir("."):
  print(item)

print("trying to connect to database.")
conn = psycopg2.connect(
  dbname = dbname,
  user = open(f"{secrets_path}/db_user{file_ending}").read().strip(),
  password = open(f"{secrets_path}/db_password{file_ending}").read().strip(),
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
