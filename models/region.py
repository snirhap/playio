from typing import List
from models.item import Item
import constants as c
import random
from logger import logger

class Region:
    # 10x10 cell within world
    def __init__(self, i, j):
        self.i = i
        self.j = j
        self.items: List[Item] = []

    def __repr__(self):
        return f'Region ({self.i},{self.j}) items: {self.items}'

    def to_dict(self):
        return {
            "cell_i": self.i,
            "cell_j": self.j,
            "items": [item.to_dict() for item in self.items]
        }

    @property
    def min_x(self):
        return self.i * c.CELL_SIZE
    
    @property
    def max_x(self):
        return (self.i + 1) * c.CELL_SIZE
    
    @property
    def min_y(self):
        return self.j * c.CELL_SIZE
    
    @property
    def max_y(self):
        return (self.j + 1) * c.CELL_SIZE
    
    def no_collison(self, new_item: Item) -> bool:
        for existing_item in self.items:
            if not (
                new_item.x + new_item.width < existing_item.x or # new completely left
                new_item.x > existing_item.x + existing_item.width or # new completely right
                new_item.y + new_item.height < existing_item.y or # new completely below
                new_item.y > existing_item.y + existing_item.height # new completely above
            ): 
                # Collision detected
                logger.debug(f'[Region ({self.i}, {self.j})] item {new_item.name} with coordinates ({new_item.x}, {new_item.y}) has collided with {existing_item.name} with coordinates ({existing_item.x}, {existing_item.y})')
                return False
        return True

    def create_item(self, name, size):
        # creates a new item in a random coordinates within a region
        item_width = size[c.WIDTH_INDEX]
        item_height = size[c.HEIGHT_INDEX]
        random_x = round(random.uniform(self.min_x, self.max_x - item_width), 2) # do not override region width
        random_y = round(random.uniform(self.min_y, self.max_y - item_height), 2) # do not override region height
        return Item(name, item_width, item_height, random_x, random_y)

    def place_item(self, new_item: Item):
        # check collision with other items in region before adding a new one
        if self.no_collison(new_item):
            self.items.append(new_item)
            logger.info(f'[Region ({self.i}, {self.j})] new item {new_item.name} was added')
            return True
        return False
