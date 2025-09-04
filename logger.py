import logging
import os 
import constants as c

os.makedirs(c.OUTPUT_FOLDER, exist_ok=True)

logging.basicConfig(
    filename=c.LOG_FILE,
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

logger = logging.getLogger("world_logger")