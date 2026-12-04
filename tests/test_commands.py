"""Tests for engine/commands.py (undo/redo)."""

from engine.commands import CommandHistory, PaintCellCommand
from engine.world import World
from config import TerrainType


def test_paint_command_execute_undo():
    world = World(width=3, height=3)
    cmd = PaintCellCommand(x=1, y=1, new_terrain=TerrainType.WATER)
    cmd.execute(world)
    assert world.get(1, 1) == TerrainType.WATER
    cmd.undo(world)
    assert world.get(1, 1) == TerrainType.GRASS


def test_history_undo_redo():
    world = World(width=3, height=3)
    history = CommandHistory()
    history.execute(PaintCellCommand(x=0, y=0, new_terrain=TerrainType.SAND), world)
    history.execute(PaintCellCommand(x=1, y=1, new_terrain=TerrainType.ROCK), world)
    assert world.get(0, 0) == TerrainType.SAND
    assert world.get(1, 1) == TerrainType.ROCK

    assert history.undo(world) is True
    assert world.get(1, 1) == TerrainType.GRASS
    assert world.get(0, 0) == TerrainType.SAND

    assert history.redo(world) is True
    assert world.get(1, 1) == TerrainType.ROCK

    # new action clears redo stack
    history.undo(world)
    history.execute(PaintCellCommand(x=2, y=2, new_terrain=TerrainType.FOREST), world)
    assert history.redo(world) is False


def test_history_empty():
    world = World(width=2, height=2)
    history = CommandHistory()
    assert history.undo(world) is False
    assert history.redo(world) is False
    assert history.can_undo is False
    assert history.can_redo is False
