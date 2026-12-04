"""Main application window for PIXELVERSE.

M2: canvas (zoom/pan/grid).
M3: editing (toolbar, paint/erase/fill/select, undo/redo, save/load/new).
"""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from config import (
    APP_NAME,
    APP_VERSION,
    DEFAULT_WORLD_HEIGHT,
    DEFAULT_WORLD_WIDTH,
    Palette,
    TerrainType,
)
from dsa.queue import Queue
from engine.commands import CommandHistory, PaintCellCommand
from engine.world import World
from algorithms.graph_search import astar
from storage.serializer import load_world, save_world
from ui.canvas import WorldCanvas
from ui.toolbar import ToolBar


class MainWindow(QMainWindow):
    """The root window of PIXELVERSE."""

    def __init__(self) -> None:
        super().__init__()
        self._world: World = World(DEFAULT_WORLD_WIDTH, DEFAULT_WORLD_HEIGHT)
        self._world_name = "Untitled World"
        self._current_file: Path | None = None
        self._active_tool = "paint"
        self._active_terrain = TerrainType.GRASS
        self._history = CommandHistory()
        self._setup_window()
        self._setup_nav_bar()
        self._setup_central_area()
        self._setup_status_bar()

    # ------------------------------------------------------------------ setup
    def _setup_window(self) -> None:
        """Configure the window title, size and minimum size."""
        self.setWindowTitle(f"{APP_NAME} v{APP_VERSION}")
        self.resize(1400, 860)
        self.setMinimumSize(1100, 700)

    def _setup_nav_bar(self) -> None:
        """Build the top navigation bar with logo, world name and actions."""
        nav = QWidget()
        nav.setFixedHeight(48)
        nav.setStyleSheet(
            f"background-color: {Palette.BG_PANEL}; "
            f"border-bottom: 1px solid {Palette.BORDER};"
        )
        layout = QHBoxLayout(nav)
        layout.setContentsMargins(12, 0, 12, 0)
        layout.setSpacing(8)

        # Logo / app name
        logo = QLabel("◆ PIXELVERSE")
        logo.setStyleSheet(
            f"color: {Palette.ACCENT_TEAL}; font-weight: bold; font-size: 15px;"
        )
        layout.addWidget(logo)

        # Current world name
        self.world_name_label = QLabel("Untitled World")
        self.world_name_label.setStyleSheet(
            f"color: {Palette.TEXT_SECONDARY}; font-size: 13px;"
        )
        layout.addWidget(self.world_name_label)

        layout.addStretch(1)

        # Zoom controls (MILESTONE 2)
        zoom_out_btn = QPushButton("−")
        zoom_out_btn.setFixedSize(28, 28)
        zoom_out_btn.setStyleSheet(self._tool_button_style())
        zoom_out_btn.clicked.connect(self._on_zoom_out)
        layout.addWidget(zoom_out_btn)

        self.zoom_label = QLabel("100%")
        self.zoom_label.setStyleSheet(
            f"color: {Palette.TEXT_SECONDARY}; font-size: 12px; min-width: 48px;"
            "text-align: center;"
        )
        self.zoom_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.zoom_label)

        zoom_in_btn = QPushButton("+")
        zoom_in_btn.setFixedSize(28, 28)
        zoom_in_btn.setStyleSheet(self._tool_button_style())
        zoom_in_btn.clicked.connect(self._on_zoom_in)
        layout.addWidget(zoom_in_btn)

        self.grid_btn = QPushButton("Grid")
        self.grid_btn.setFixedHeight(28)
        self.grid_btn.setCheckable(True)
        self.grid_btn.setChecked(True)
        self.grid_btn.setStyleSheet(self._tool_button_style())
        self.grid_btn.clicked.connect(self._on_toggle_grid)
        layout.addWidget(self.grid_btn)

        # Application status
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet(
            f"color: {Palette.ACCENT_TEAL}; font-size: 12px;"
        )
        layout.addWidget(self.status_label)

        self._nav_bar = nav

    def _setup_central_area(self) -> None:
        """Create the central area with toolbar and world canvas."""
        central = QWidget()
        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addWidget(self._nav_bar)

        body = QWidget()
        body_layout = QHBoxLayout(body)
        body_layout.setContentsMargins(0, 0, 0, 0)
        body_layout.setSpacing(0)

        self.toolbar = ToolBar()
        self.toolbar.tool_changed.connect(self._on_tool_changed)
        self.toolbar.terrain_changed.connect(self._on_terrain_changed)
        self.toolbar.action_requested.connect(self._on_action_requested)
        body_layout.addWidget(self.toolbar)

        # World canvas
        self.canvas = WorldCanvas(self._world)
        self.canvas.zoom_changed.connect(self._on_zoom_changed)
        self.canvas.grid_toggled.connect(self._on_grid_toggled)
        self.canvas.cell_hovered.connect(self._on_cell_hovered)
        self.canvas.cell_clicked.connect(self._on_cell_clicked)
        body_layout.addWidget(self.canvas, 1)

        root.addWidget(body, 1)
        self.setCentralWidget(central)

    def _setup_status_bar(self) -> None:
        """Create the bottom status bar."""
        self.statusBar().showMessage(
            "Ready — paint terrain, then use Undo/Redo/Save from the left toolbar."
        )

    # ------------------------------------------------------------------ helpers
    @staticmethod
    def _tool_button_style() -> str:
        """Shared stylesheet for the small toolbar buttons."""
        return (
            f"QPushButton {{"
            f"  background-color: {Palette.BG_CARD};"
            f"  color: {Palette.TEXT_PRIMARY};"
            f"  border: 1px solid {Palette.BORDER};"
            f"  border-radius: 4px;"
            f"  padding: 2px 8px;"
            f"}}"
            f"QPushButton:hover {{"
            f"  background-color: {Palette.BG_HOVER};"
            f"}}"
            f"QPushButton:checked {{"
            f"  background-color: {Palette.ACCENT_TEAL};"
            f"  color: {Palette.BG_DEEP};"
            f"}}"
        )

    # ------------------------------------------------------------------ canvas signals
    def _on_zoom_in(self) -> None:
        self.canvas.zoom_in()

    def _on_zoom_out(self) -> None:
        self.canvas.zoom_out()

    def _on_zoom_changed(self, zoom: float) -> None:
        self.zoom_label.setText(f"{int(zoom * 100)}%")

    def _on_toggle_grid(self) -> None:
        self.canvas.set_grid_visible(self.grid_btn.isChecked())

    def _on_grid_toggled(self, visible: bool) -> None:
        self.grid_btn.setChecked(visible)
        self.status_label.setText(f"Grid {'visible' if visible else 'hidden'}")

    def _on_cell_hovered(self, x: int, y: int) -> None:
        terrain = self._world.get(x, y)
        self.status_label.setText(f"Cell ({x}, {y}) — {terrain}")
        self.statusBar().showMessage(f"Cell ({x}, {y}) — {terrain} | Tool: {self._active_tool}")

    def _on_cell_clicked(self, x: int, y: int) -> None:
        if self._active_tool == "select":
            terrain = self._world.get(x, y)
            self.set_status(f"Selected ({x}, {y}) — {terrain}")
            return
        if self._active_tool == "fill":
            self._flood_fill(x, y, self._active_terrain)
            return
        # paint or erase
        terrain = TerrainType.GRASS if self._active_tool == "erase" else self._active_terrain
        current = self._world.get(x, y)
        if current == terrain:
            return
        cmd = PaintCellCommand(x=x, y=y, new_terrain=terrain, old_terrain=current)
        self._history.execute(cmd, self._world)
        self.canvas.refresh()
        self.statusBar().showMessage(f"Painted ({x}, {y}) -> {terrain}")

    # ------------------------------------------------------------------ tool actions
    def _on_tool_changed(self, tool: str) -> None:
        self._active_tool = tool
        self.set_status(f"Tool: {tool}")

    def _on_terrain_changed(self, terrain: str) -> None:
        self._active_terrain = terrain
        self._active_tool = "paint"
        self.toolbar.select_tool("paint")
        self.set_status(f"Terrain: {terrain}")

    def _on_action_requested(self, action: str) -> None:
        if action == "undo":
            if self._history.undo(self._world):
                self.canvas.refresh()
                self.set_status("Undo")
            else:
                self.set_status("Nothing to undo")
        elif action == "redo":
            if self._history.redo(self._world):
                self.canvas.refresh()
                self.set_status("Redo")
            else:
                self.set_status("Nothing to redo")
        elif action == "save":
            self._save_world()
        elif action == "load":
            self._load_world()
        elif action == "new":
            self._new_world()
        elif action == "path":
            self._find_demo_path()
        elif action == "clearpath":
            self.canvas.clear_path()
            self.set_status("Path cleared")

    def _flood_fill(self, x: int, y: int, replacement: str) -> None:
        """4-connected flood fill using our Queue (DSA)."""
        target = self._world.get(x, y)
        if target == replacement:
            return
        q: Queue[tuple[int, int]] = Queue()
        q.enqueue((x, y))
        seen = set()
        changed = 0
        while q:
            cx, cy = q.dequeue()
            if (cx, cy) in seen or not self._world.in_bounds(cx, cy):
                continue
            seen.add((cx, cy))
            if self._world.get(cx, cy) != target:
                continue
            cmd = PaintCellCommand(x=cx, y=cy, new_terrain=replacement, old_terrain=target)
            self._history.execute(cmd, self._world)
            changed += 1
            for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                if self._world.in_bounds(nx, ny) and (nx, ny) not in seen:
                    q.enqueue((nx, ny))
        self.canvas.refresh()
        self.set_status(f"Fill: changed {changed} cells to {replacement}")

    def _save_world(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "Save World", str(self._current_file or "world.pvworld"), "PIXELVERSE World (*.pvworld *.json)")
        if not path:
            return
        file_path = save_world(self._world, path, name=self._world_name)
        self._current_file = file_path
        self.set_status(f"Saved: {file_path.name}")

    def _load_world(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, "Load World", "", "PIXELVERSE World (*.pvworld *.json);;All Files (*)")
        if not path:
            return
        try:
            world, name = load_world(path)
        except Exception as exc:  # noqa: BLE001
            QMessageBox.critical(self, "Load failed", str(exc))
            return
        self._world = world
        self._world_name = name
        self._current_file = Path(path)
        self._history.clear()
        self.canvas.set_world(self._world)
        self.set_world_name(name)
        self.set_status(f"Loaded: {self._current_file.name}")

    def _new_world(self) -> None:
        self._world = World(DEFAULT_WORLD_WIDTH, DEFAULT_WORLD_HEIGHT)
        self._world_name = "Untitled World"
        self._current_file = None
        self._history.clear()
        self.canvas.set_world(self._world)
        self.canvas.clear_path()
        self.set_world_name(self._world_name)
        self.set_status("New world created")

    def _find_demo_path(self) -> None:
        """Find a path from top-left to bottom-right using A* (demo/acceptance)."""
        start = (0, 0)
        goal = (self._world.width - 1, self._world.height - 1)

        def passable(x: int, y: int) -> bool:
            t = self._world.get(x, y)
            from config import TERRAIN_PROPERTIES
            return bool(TERRAIN_PROPERTIES[t]["walkable"])

        from config import TERRAIN_PROPERTIES
        def cost(x: int, y: int) -> float:
            return float(TERRAIN_PROPERTIES[self._world.get(x, y)]["movement_cost"])

        path = astar(start, goal, passable, self._world.width, self._world.height, cost=cost)
        if not path:
            self.canvas.clear_path()
            self.set_status("No path found")
            return
        self.canvas.set_path(path)
        self.set_status(f"A* path found: {len(path)} cells")

    # ------------------------------------------------------------------ public API
    def set_world_name(self, name: str) -> None:
        """Update the world name shown in the navigation bar."""
        self._world_name = name
        self.world_name_label.setText(name)

    def set_status(self, message: str) -> None:
        """Update the application status text."""
        self.status_label.setText(message)
        self.statusBar().showMessage(message)
