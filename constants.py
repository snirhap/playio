from datetime import datetime

WIDTH_INDEX = 0
HEIGHT_INDEX = 1
WORLD_WIDTH = 100
WORLD_HEIGHT = 100
REGION_WIDTH = 10
REGION_HEIGHT = 10
CELL_SIZE = 10 # For coordinates calculation
PLACEMENT_RETRIES = 100
TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
OUTPUT_FOLDER = f"outputs/{TIMESTAMP}"
OUTPUT_JSON = f"{OUTPUT_FOLDER}/world.json"
LOG_FILE = f"{OUTPUT_FOLDER}/world.log"
DEFAULT_VISUAL_FILENAME = "world.png"