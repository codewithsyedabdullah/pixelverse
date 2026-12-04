"""Undoable commands for world editing.

Commands are small objects that know how to apply and undo a change.
They are stored in a :class:`dsa.stack.Stack` for undo/redo.
"""

from __future__ import annotations

from dataclasses import dataclass

from engine.world import World


class Command:
    """Base command interface."""

    def execute(self, world: World) -> None:
        raise NotImplementedError

    def undo(self, world: World) -> None:
        raise NotImplementedError


@dataclass
class PaintCellCommand(Command):
    """Change one cell's terrain and remember the previous value."""

    x: int
    y: int
    new_terrain: str
    old_terrain: str | None = None

    def execute(self, world: World) -> None:
        if self.old_terrain is None:
            self.old_terrain = world.get(self.x, self.y)
        world.set(self.x, self.y, self.new_terrain)

    def undo(self, world: World) -> None:
        if self.old_terrain is None:
            return
        world.set(self.x, self.y, self.old_terrain)


class CommandHistory:
    """Undo/redo stacks for world editing commands."""

    def __init__(self) -> None:
        from dsa.stack import Stack

        self._undo: Stack[Command] = Stack()
        self._redo: Stack[Command] = Stack()

    @property
    def can_undo(self) -> bool:
        return bool(self._undo)

    @property
    def can_redo(self) -> bool:
        return bool(self._redo)

    def execute(self, command: Command, world: World) -> None:
        command.execute(world)
        self._undo.push(command)
        self._redo.clear()

    def undo(self, world: World) -> bool:
        command = self._undo.pop()
        if command is None:
            return False
        command.undo(world)
        self._redo.push(command)
        return True

    def redo(self, world: World) -> bool:
        command = self._redo.pop()
        if command is None:
            return False
        command.execute(world)
        self._undo.push(command)
        return True

    def clear(self) -> None:
        self._undo.clear()
        self._redo.clear()
