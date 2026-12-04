"""Tests for storage/serializer.py (JSON save/load)."""

from __future__ import annotations

import pytest

from config import TerrainType
from engine.world import World
from storage.serializer import load_world, save_world, world_from_dict, world_to_dict


def test_world_round_trip_dict():
    world = World(width=3, height=2)
    world.set(0, 0, TerrainType.WATER)
    world.set(2, 1, TerrainType.FOREST)
    data = world_to_dict(world, name="Test")
    restored, name = world_from_dict(data)
    assert name == "Test"
    assert restored.width == 3
    assert restored.height == 2
    assert restored.get(0, 0) == TerrainType.WATER
    assert restored.get(2, 1) == TerrainType.FOREST
    assert restored.get(1, 1) == TerrainType.GRASS


def test_save_load_file(tmp_path):
    world = World(width=4, height=4)
    world.set(1, 1, TerrainType.ROCK)
    path = tmp_path / "world.pvworld"
    save_world(world, path, name="My World")
    loaded, name = load_world(path)
    assert name == "My World"
    assert loaded.get(1, 1) == TerrainType.ROCK
    assert loaded.width == 4


def test_invalid_world_data():
    with pytest.raises(ValueError):
        world_from_dict({"width": 2, "height": 2, "cells": [[TerrainType.GRASS]]})
    with pytest.raises(ValueError):
        world_from_dict({"width": 2, "height": 1, "cells": [["lava", TerrainType.GRASS]]})
