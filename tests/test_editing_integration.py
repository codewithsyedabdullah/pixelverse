"""Integration test for M3 editing flow (headless)."""

from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

from config import TerrainType
from engine.world import World
from storage.serializer import load_world, save_world
from ui.canvas import WorldCanvas
from ui.main_window import MainWindow


def _app():
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app


def test_canvas_refresh_after_world_change():
    _app()
    world = World(width=5, height=5)
    canvas = WorldCanvas(world)
    world.set(1, 1, TerrainType.WATER)
    canvas.refresh()
    # ensure no crash and scene still has 25 cells
    from ui.canvas import _CellItem

    assert len([i for i in canvas.scene().items() if isinstance(i, _CellItem)]) == 25


def test_main_window_paint_undo_save_load_round_trip(tmp_path):
    _app()
    w = MainWindow()
    # simulate paint
    w._active_tool = "paint"
    w._active_terrain = TerrainType.FOREST
    w._on_cell_clicked(2, 2)
    assert w._world.get(2, 2) == TerrainType.FOREST

    # undo
    w._on_action_requested("undo")
    assert w._world.get(2, 2) == TerrainType.GRASS

    # redo
    w._on_action_requested("redo")
    assert w._world.get(2, 2) == TerrainType.FOREST

    # save/load round trip via serializer directly (dialog-free)
    path = tmp_path / "test.pvworld"
    save_world(w._world, path, name="RoundTrip")
    loaded, name = load_world(path)
    assert name == "RoundTrip"
    assert loaded.get(2, 2) == TerrainType.FOREST
