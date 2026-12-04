"""JSON save/load for PIXELVERSE worlds."""

from __future__ import annotations

import json
from pathlib import Path

from config import TERRAIN_PROPERTIES, TerrainType
from engine.world import World


def world_to_dict(world: World, name: str = "Untitled World") -> dict:
    """Serialize a world to a plain dict."""
    return {
        "name": name,
        "width": world.width,
        "height": world.height,
        "default_terrain": world.default_terrain,
        "cells": world.rows(),
    }


def world_from_dict(data: dict) -> tuple[World, str]:
    """Deserialize a world from a dict. Returns (world, name)."""
    if not isinstance(data, dict):
        raise ValueError("World data must be an object")

    for key in ("width", "height", "cells"):
        if key not in data:
            raise ValueError(f"Missing required key: {key}")

    width = int(data["width"])
    height = int(data["height"])
    name = str(data.get("name", "Untitled World"))
    default_terrain = data.get("default_terrain", TerrainType.GRASS)
    if default_terrain not in TERRAIN_PROPERTIES:
        raise ValueError(f"Unknown default terrain: {default_terrain!r}")

    world = World(width=width, height=height, default_terrain=default_terrain)
    cells = data["cells"]
    if not isinstance(cells, list) or len(cells) != height:
        raise ValueError("Cells must be a list with one row per world height")

    for y, row in enumerate(cells):
        if not isinstance(row, list) or len(row) != width:
            raise ValueError(f"Row {y} must have width {width}")
        for x, terrain in enumerate(row):
            if terrain not in TERRAIN_PROPERTIES:
                raise ValueError(f"Unknown terrain at ({x}, {y}): {terrain!r}")
            world.set(x, y, terrain)
    return world, name


def save_world(world: World, path: str | Path, name: str = "Untitled World") -> Path:
    """Save a world to a JSON file."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    payload = world_to_dict(world, name=name)
    file_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return file_path


def load_world(path: str | Path) -> tuple[World, str]:
    """Load a world from a JSON file."""
    file_path = Path(path)
    data = json.loads(file_path.read_text(encoding="utf-8"))
    return world_from_dict(data)
