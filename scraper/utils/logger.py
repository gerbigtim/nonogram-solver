import logging
import os
from datetime import datetime

# Create a file handler to be used by all loggers
log_dir = ".logs"
os.makedirs(log_dir, exist_ok=True)
log_file = os.path.join(log_dir, f"log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
file_handler = logging.FileHandler(log_file)
file_handler.setLevel(logging.DEBUG)
file_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_format)

def setup_logger(name):
  """
  Set up a logger with the specified name.

  :param name: The name of the logger
  """
  # Create a custom logger
  logger = logging.getLogger(name)

  # Set the default log level
  logger.setLevel(logging.DEBUG)

  # Create console handler
  console_handler = logging.StreamHandler()
  console_handler.setLevel(logging.DEBUG)
  console_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
  console_handler.setFormatter(console_format)

  # Add handlers to the logger
  logger.addHandler(console_handler)
  logger.addHandler(file_handler)

  return logger
