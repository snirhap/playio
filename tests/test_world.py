import pytest
from models.world import World
from models.item import Item

@pytest.fixture
def world():
    config = {
        "items": [
            {"name": "rock", "size": [2, 1], "count_per_cell": 1}
        ]
    }
    world = World(config)
    return world

def test_valid_config(world):
    assert world.is_config_valid() == True

def test_create_map(world):
    world.create_map(fill_map=False)
    assert len(world.map) > 0

def test_fill_map(world):
    world.create_map()
    for row in world.map:
        for region in row:
            assert len(region.items) == 1

def test_invalid_config_missing_items():
    config = {}
    with pytest.raises(ValueError, match='config items are missing'):
        world = World(config)
        world.is_config_valid()

def test_invalid_config_wrong_type():
    config = {"items": "not a list"}
    with pytest.raises(ValueError, match='config items are missing'):
        world = World(config)
        world.is_config_valid()

def test_invalid_item_size_type():
    config = {"items": [{"name": "rock", "size": "wrong", "count_per_cell": 1}]}
    with pytest.raises(ValueError, match="invalid item size"):
        world = World(config)
        world.is_config_valid()

def test_invalid_item_count_type():
    config = {"items": [{"name": "rock", "size": [2, 1], "count_per_cell": "one"}]}
    with pytest.raises(ValueError, match="'count_per_cell' must be an integer for item"):
        world = World(config)
        world.is_config_valid()

def test_exceed_sizes():
    config = {"items": [{"name": "rock", "size": [200, 100], "count_per_cell": 3}]}
    with pytest.raises(ValueError, match="item size exceeds region size"):
        world = World(config)
        world.is_config_valid()

def test_duplicate_item_names():
    config = {
        "items": [
            {"name": "rock", "size": [2, 1], "count_per_cell": 1},
            {"name": "rock", "size": [1, 1], "count_per_cell": 2}
        ]
    }
    with pytest.raises(ValueError, match="duplicate item names detected"):
        world = World(config)
        world.is_config_valid()


def test_convert_to_dict(world):
    world.create_map()
    d = world.convert_world_to_dict()
    assert isinstance(d, dict)
    for key, value in d.items():
        assert "cell_i" in value
        assert "cell_j" in value
        assert "items" in value

def test_no_collision(world):
    world.create_map()
    for row in world.map:
        for region in row:
            positions = [(item.x, item.y) for item in region.items]
            assert len(positions) == len(set(positions)) 

def test_collison(world):
    world.create_map(fill_map=False)
    region = world.map[0][0]
    item1 = Item("item1", 1, 1, 5.5, 5.5)
    item2 = Item("item2", 1, 1, 5.5, 5.5)
    assert region.place_item(item1) == True
    assert region.place_item(item2) == False

def test_place_cell_filler(world, tmp_path):
    world.create_map(fill_map=False)
    region = world.map[0][0]
    item1 = Item("item1", 10, 10, 0, 0)
    assert region.place_item(item1) == True

    fig = world.visualize_world()
    output_file = tmp_path / "test.png" 
    world.save_visualization(fig, tmp_path, 'test.png')
    assert output_file.exists()
    assert output_file.stat().st_size > 0

def test_items_overload():
    config = {
        "items": [
            {"name": "rock", "size": [2, 1], "count_per_cell": 100}
        ]
    }
    world = World(config)
    
    with pytest.raises(RuntimeError, match="could not place a new item"):
        world.create_map()