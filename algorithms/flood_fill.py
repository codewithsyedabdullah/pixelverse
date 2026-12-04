"""4-connected flood fill algorithm (grid-based)."""

from __future__ import annotations

from typing import Callable

from dsa.queue import Queue


def flood_fill_grid(width: int, height: int, start: tuple[int, int], passable: Callable[[int, int], bool], visit: Callable[[int, int], None]) -> list[tuple[int, int]]:
    """Return all connected cells from start that satisfy passable(), 4-neighborhood."""
    sx, sy = start
    if not (0 <= sx < width and 0 <= sy < height) or not passable(sx, sy):
        return []
    q: Queue[tuple[int, int]] = Queue()
    q.enqueue((sx, sy))
    seen: set[tuple[int, int]] = set()
    out: list[tuple[int, int]] = []
    while q:
        x, y = q.dequeue()
        if (x, y) in seen:
            continue
        if not (0 <= x < width and 0 <= y < height):
            continue
        if not passable(x, y):
            continue
        seen.add((x, y))
        visit(x, y)
        out.append((x, y))
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if (nx, ny) not in seen:
                q.enqueue((nx, ny))
    return out
