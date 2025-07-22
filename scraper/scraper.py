import requests
from bs4 import BeautifulSoup
import psycopg2
import json

PUZZLE_ID = 77053
URL = f"https://www.nonograms.org/nonograms/i/{PUZZLE_ID}"

print(URL)
