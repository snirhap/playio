# World Simulation Assignment

This project implements a simple world simulation where a grid-based map is divided into regions (10x10) and populated with items (e.g., rocks). 
Each item has configurable properties such as size and count. The script ensures items are placed without collisions and validates configurations.

## Features

### World & Regions

- The world is defined by ```WORLD_WIDTH```, ```WORLD_HEIGHT```, ```REGION_WIDTH``` and ```REGION_HEIGHT```.

- Each region can hold items with spatial constraints.

- Map dimensions are defined in ```constants.py```

### Items

- Configurable via a dictionary:

```config.json```
```
{
    "items": [
        { "name": "crate", "size": [1.5, 1], "count_per_cell": 2 },
        { "name": "barrel", "size": [1.0, 1.0], "count_per_cell": 3 },
        { "name": "rock", "size": [2.0, 1.2], "count_per_cell": 1 }
    ]
}
```

- Collision detection prevents overlapping items.

### Configuration Validation

- Ensures provided item definitions are valid before map creation.

### Logging

- Events and errors are logged to a file.

### Testing

- Unit tests written with ```pytest```.
- Covers configuration validity, map creation, filling maps with items, collision handling, and failure cases.

## Setup & Usage

1. Clone the repo

```
git clone snirhap/playio
```

2. Install dependencies

```
pip3 install -r requirements.txt
```

3. Run tests

```
pytest -v
```

4. Run logic

```
python3 place_items.py "config.json" 
```