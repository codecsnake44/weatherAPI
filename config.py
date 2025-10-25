import logging
import os

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
LOG_FILE = os.getenv("LOG_FILE", "app.log")

LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"

logging.basicConfig(
    level = LOG_LEVEL,
    format = LOG_FORMAT,
    handlers = [
        logging.FileHandler(LOG_FILE, mode = "a")
    ] 
)

logger = logging.getLogger("weatherAPI")