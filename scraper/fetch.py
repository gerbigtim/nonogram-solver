"""This module connects to Nonogram websites and fetches the html."""

import requests

from utils.logger import setup_logger

BASE_URL = "https://www.nonograms.org/nonograms/i/"

logger = setup_logger("fetch")

def fetch_puzzle_html(puzzle_id: int) -> str:
  url = f"{BASE_URL}{puzzle_id}"
  logger.info(f"Fetching HTML from '{url}'")
  try:
    response = requests.get(url)
    response.raise_for_status()
    return response.text
  except requests.HTTPError as e:
    logger.error(f"HTTP error occurred while fetching {url}: {e.response.status_code} {e.response.reason}")
    raise
  except requests.RequestException as e:
    logger.error(f"An error occurred while fetching {url}: {e.response.status_code} {e.response.reason}")
    raise
