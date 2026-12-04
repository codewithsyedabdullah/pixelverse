"""Left tool palette for world editing (MILESTONE 3)."""

from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QButtonGroup,
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from config import Palette, TerrainType, TERRAIN_PROPERTIES


class ToolBar(QFrame):
    """Vertical tool palette.

    Signals
    -------
    tool_changed(str): 'paint' | 'erase' | 'fill' | 'select'
    terrain_changed(str): terrain type name
    action_requested(str): 'undo' | 'redo' | 'save' | 'load' | 'new'
    """

    tool_changed = Signal(str)
    terrain_changed = Signal(str)
    action_requested = Signal(str)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setFixedWidth(170)
        self.setStyleSheet(
            f"QFrame {{ background-color: {Palette.BG_PANEL}; border-right: 1px solid {Palette.BORDER}; }}"
            f"QLabel {{ color: {Palette.TEXT_SECONDARY}; font-size: 11px; }}"
        )
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        layout.addWidget(self._title("TOOLS"))
        self._tool_group = QButtonGroup(self)
        self._tool_group.setExclusive(True)
        self._tool_buttons: dict[str, QPushButton] = {}
        for tool in ("paint", "erase", "fill", "select"):
            btn = self._make_button(tool.capitalize(), checkable=True)
            self._tool_group.addButton(btn)
            self._tool_buttons[tool] = btn
            btn.clicked.connect(lambda _=False, t=tool: self.tool_changed.emit(t))
            layout.addWidget(btn)
        self._tool_buttons["paint"].setChecked(True)

        layout.addSpacing(8)
        layout.addWidget(self._title("TERRAIN"))
        self._terrain_group = QButtonGroup(self)
        self._terrain_group.setExclusive(True)
        self._terrain_buttons: dict[str, QPushButton] = {}
        for terrain in TerrainType.ALL:
            color = TERRAIN_PROPERTIES[terrain]["color"]
            btn = self._make_button(terrain.capitalize(), checkable=True)
            btn.setStyleSheet(self._button_style(color_hint=color))
            self._terrain_group.addButton(btn)
            self._terrain_buttons[terrain] = btn
            btn.clicked.connect(lambda _=False, t=terrain: self.terrain_changed.emit(t))
            layout.addWidget(btn)
        self._terrain_buttons[TerrainType.GRASS].setChecked(True)

        layout.addSpacing(8)
        layout.addWidget(self._title("ACTIONS"))
        for action in ("undo", "redo", "save", "load", "new", "path", "clearpath"):
            label = "Find Path" if action == "path" else ("Clear Path" if action == "clearpath" else action.capitalize())
            btn = self._make_button(label)
            btn.clicked.connect(lambda _=False, a=action: self.action_requested.emit(a))
            layout.addWidget(btn)

        layout.addStretch(1)
        hint = QLabel("Tip: left-click to paint.\nMiddle-drag to pan.")
        hint.setWordWrap(True)
        hint.setStyleSheet(f"color: {Palette.TEXT_DISABLED}; font-size: 10px;")
        layout.addWidget(hint)

    def select_tool(self, tool: str) -> None:
        if tool in self._tool_buttons:
            self._tool_buttons[tool].setChecked(True)

    def select_terrain(self, terrain: str) -> None:
        if terrain in self._terrain_buttons:
            self._terrain_buttons[terrain].setChecked(True)

    def _title(self, text: str) -> QLabel:
        label = QLabel(text)
        label.setStyleSheet(f"color: {Palette.TEXT_SECONDARY}; font-size: 10px; font-weight: bold; letter-spacing: 1px;")
        return label

    def _make_button(self, text: str, checkable: bool = False) -> QPushButton:
        btn = QPushButton(text)
        btn.setCheckable(checkable)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setFixedHeight(30)
        btn.setStyleSheet(self._button_style())
        return btn

    @staticmethod
    def _button_style(color_hint: str | None = None) -> str:
        accent = color_hint or Palette.ACCENT_TEAL
        return (
            f"QPushButton {{ background-color: {Palette.BG_CARD}; color: {Palette.TEXT_PRIMARY}; "
            f"border: 1px solid {Palette.BORDER}; border-radius: 4px; text-align: left; padding: 4px 8px; }}"
            f"QPushButton:hover {{ background-color: {Palette.BG_HOVER}; }}"
            f"QPushButton:checked {{ background-color: {accent}; color: {Palette.BG_DEEP}; border-color: {accent}; font-weight: bold; }}"
        )
