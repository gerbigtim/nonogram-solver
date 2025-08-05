from utils.logger import setup_logger
from fetch import fetch_puzzle_html

logger = setup_logger("main")

def main():
  puzzle_id = 77202
  html = fetch_puzzle_html(puzzle_id)
  logger.debug(f"HTML:\n{html}")


if __name__ == "__main__":
  main()
