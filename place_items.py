import json
import argparse
from models.world import World
from logger import setup_logger

def main():
    parser = argparse.ArgumentParser(description="World Map Filler. Please provide a json config file")
    parser.add_argument("filename", help="Input file name")
    args = parser.parse_args()

    logger = setup_logger()

    try:
        with open(args.filename, "r") as config_file:
            config_content = json.load(config_file)
    except FileNotFoundError:
        logger.error(f"Config file {args.filename} not found")
        return

    world = World(config_content)
    world.create_map()
    world.export_world_to_file()
    fig = world.visualize_world()
    world.save_visualization(fig)
    
if __name__ == '__main__':
    main()