import logging
import os 
import constants as c

logger = logging.getLogger("world_logger")

def setup_logger(log_file: str = c.LOG_FILE):
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='[%(levelname)s] %(asctime)s - %(message)s',
    )
    return logger
