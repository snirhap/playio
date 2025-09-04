import os
import constants as c
from models.region import Region
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
import json
from logger import logger

class World:
    def __init__(self, config: dict):
        self.map = None
        self.config = config

    def is_config_valid(self):
        items = self.config.get("items")

        # "name", "size" and "count_per_cell" keys exist
        if not items or not isinstance(items, list):
            return False
        
        # check every element is valid (right data type)
        item_names = []
        required_keys = {"name", "size", "count_per_cell"}

        for item_type in items:
            # all required keys exist
            if not required_keys.issubset(item_type):
                logger.error("[Config validation] required keys are missing")
                return False

            # size is a list containing 2 numerics
            item_size = item_type["size"]
            if not (isinstance(item_size, list) and len(item_size) == 2 and all(isinstance(x, (int, float)) for x in item_size)):
                logger.error(f"[Config validation] invalid item size for {item_type["name"]}")
                return False
            
            # size can potentially fit each region
            if any(val > c.REGION_SIZE for val in item_size):
                logger.error(f"[Config validation] item size exceeds region size for item {item_type["name"]}")
                return False

            # count_per_cell is an integer
            if not isinstance(item_type["count_per_cell"], int):
                logger.error(f"[Config validation] 'count_per_cell' must be an integer for item {item_type["name"]}")
                return False
            
            item_names.append(item_type["name"])
        
        # no duplicate item names
        if len(item_names) != len(set(item_names)):
            logger.error(f"[Config validation] duplicate item names detected")
            return False

        logger.info('[Config validation] config is valid.')
        return True

    def create_map(self, fill_map: bool = True):
        if self.is_config_valid():
            self.map = [
                [Region(i, j) for j in range(c.WORLD_WIDTH // c.REGION_SIZE)] for i in range(c.WORLD_HEIGHT // c.REGION_SIZE)
            ]
            logger.info('World map has been created')
        else:
            raise RuntimeError("Invalid Config")
        
        self.fill_map() if fill_map else None
        logger.info('World map has been filled with items')

        return self.map

    def fill_map(self):
        # iterate thru each region
        for i in range(c.WORLD_HEIGHT // c.REGION_SIZE):
            for j in range(c.WORLD_WIDTH // c.REGION_SIZE):
                region = self.map[i][j]
                # iterate thru each item type in config
                for item_type in self.config["items"]:
                    # add 'count_per_cell' for that item type
                    for _ in range(item_type["count_per_cell"]):
                        for retry in range(c.PLACEMENT_RETRIES):
                            new_item = region.create_item(item_type["name"], item_type["size"])
                            placed_succeed = region.place_item(new_item)
                            if placed_succeed:
                                logger.info(f'[Region ({region.i}, {region.j})] item {new_item.name} placed in ({new_item.x}, {new_item.y}) (retry {retry}/{c.PLACEMENT_RETRIES}) ')
                                break
                            else:
                                logger.debug(f'[Region ({region.i}, {region.j})] item {new_item.name} could not be placed in ({new_item.x}, {new_item.y}) (retry {retry}/{c.PLACEMENT_RETRIES})')
                        if not placed_succeed:
                            raise RuntimeError(f'[Region ({region.i}, {region.j})] could not place a new item {item_type} after {c.PLACEMENT_RETRIES} retries')
    
    def convert_world_to_dict(self) -> dict:
        result = dict()
        for i in range(c.WORLD_HEIGHT // c.REGION_SIZE):
            for j in range(c.WORLD_WIDTH // c.REGION_SIZE):
                result[f'({i},{j})'] = self.map[i][j].to_dict()
        return result

    def export_world_to_file(self):
        result = self.convert_world_to_dict()
        os.makedirs(c.OUTPUT_FOLDER, exist_ok=True)
        
        with open(c.OUTPUT_JSON, "w") as f:
            json.dump(result, f, indent=4)
        logger.info(f"World exported to {c.OUTPUT_JSON}")
        return result
    
    def visualize_world(self, filename: str = c.DEFAULT_VISUAL_FILE):
        fig, ax = plt.subplots(figsize=(12, 10))

        ax.set_xlim(0, c.WORLD_WIDTH)
        ax.set_ylim(0, c.WORLD_HEIGHT)

        for x in range(0, c.WORLD_WIDTH + 1, c.REGION_SIZE):
            ax.axvline(x, color="gray", linewidth=0.5)

        for y in range(0, c.WORLD_HEIGHT + 1, c.REGION_SIZE):
            ax.axhline(y, color="gray", linewidth=0.5)
        
        # draw each item in self.map
        items_colors = dict()
        for i in range(c.WORLD_HEIGHT // c.REGION_SIZE):
            for j in range(c.WORLD_WIDTH // c.REGION_SIZE):
                for item in self.map[i][j].items:
                    if not items_colors.get(item.name):
                        items_colors[item.name] = (random.random(), random.random(), random.random())
                    ax.add_patch(patches.Rectangle((item.x, item.y), item.width, item.height, edgecolor="black", facecolor=items_colors[item.name], alpha=0.7))

        legend_info = []

        # set a legend with each item -> color
        for item_name, color in items_colors.items():
            legend_info.append(patches.Patch(facecolor=color, edgecolor="black", label=item_name))
        
        ax.legend(handles=legend_info, loc="upper left", bbox_to_anchor=(1, 1), borderaxespad=0.5)

        # set labels and a title
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_title("World Map Visualization")
        ax.set_aspect("equal")

        # save as image
        os.makedirs(c.OUTPUT_FOLDER, exist_ok=True)
        fig.savefig(filename, dpi=300)
        logger.info(f"World visualization saved to {filename}")
