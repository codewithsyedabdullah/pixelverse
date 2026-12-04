"""Graph/grid search algorithms: BFS, DFS, A* (from scratch).

A* uses dsa.heap.Heap as the open set priority queue.
"""

from __future__ import annotations

from typing import Callable, Dict, List, Optional, Tuple

from dsa.heap import Heap
from dsa.queue import Queue
from dsa.stack import Stack

Coord = Tuple[int, int]


def _neighbors(x: int, y: int) -> list[Coord]:
    return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]


def _reconstruct(came_from: Dict[Coord, Optional[Coord]], end: Coord) -> List[Coord]:
    path: List[Coord] = []
    cur: Optional[Coord] = end
    while cur is not None:
        path.append(cur)
        cur = came_from.get(cur)
    path.reverse()
    return path


def bfs(start: Coord, goal: Coord, passable: Callable[[int, int], bool], width: int, height: int) -> List[Coord]:
    """Breadth-first search on a 4-connected grid. Returns path including start/goal."""
    if not passable(start[0], start[1]) or not passable(goal[0], goal[1]):
        return []
    q: Queue[Coord] = Queue()
    q.enqueue(start)
    came_from: Dict[Coord, Optional[Coord]] = {start: None}
    while q:
        cur = q.dequeue()
        if cur == goal:
            return _reconstruct(came_from, goal)
        for nx, ny in _neighbors(cur[0], cur[1]):
            nxt = (nx, ny)
            if 0 <= nx < width and 0 <= ny < height and nxt not in came_from and passable(nx, ny):
                came_from[nxt] = cur
                q.enqueue(nxt)
    return []


def dfs(start: Coord, goal: Coord, passable: Callable[[int, int], bool], width: int, height: int) -> List[Coord]:
    """Depth-first search on a 4-connected grid. Returns a found path (not shortest)."""
    if not passable(start[0], start[1]) or not passable(goal[0], goal[1]):
        return []
    stack: Stack[Coord] = Stack()
    stack.push(start)
    came_from: Dict[Coord, Optional[Coord]] = {start: None}
    while stack:
        cur = stack.pop()
        if cur is None:
            break
        if cur == goal:
            return _reconstruct(came_from, goal)
        for nx, ny in _neighbors(cur[0], cur[1]):
            nxt = (nx, ny)
            if 0 <= nx < width and 0 <= ny < height and nxt not in came_from and passable(nx, ny):
                came_from[nxt] = cur
                stack.push(nxt)
    return []


def _heuristic(a: Coord, b: Coord) -> int:
    # Manhattan distance for 4-connected grid
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(start: Coord, goal: Coord, passable: Callable[[int, int], bool], width: int, height: int, cost: Callable[[int, int], float] | None = None) -> List[Coord]:
    """A* pathfinding on a 4-connected grid. Uses dsa.heap.Heap for the open set."""
    if not passable(start[0], start[1]) or not passable(goal[0], goal[1]):
        return []
    cost_fn = cost or (lambda _x, _y: 1.0)
    open_set: Heap[Coord] = Heap()
    open_set.push(start, priority=0)
    came_from: Dict[Coord, Optional[Coord]] = {start: None}
    g_score: Dict[Coord, float] = {start: 0.0}

    while open_set:
        current = open_set.pop()
        if current is None:
            break
        if current == goal:
            return _reconstruct(came_from, goal)
        for nx, ny in _neighbors(current[0], current[1]):
            nxt = (nx, ny)
            if not (0 <= nx < width and 0 <= ny < height) or not passable(nx, ny):
                continue
            tentative = g_score[current] + float(cost_fn(nx, ny))
            if tentative < g_score.get(nxt, float("inf")):
                came_from[nxt] = current
                g_score[nxt] = tentative
                f = tentative + _heuristic(nxt, goal)
                open_set.push(nxt, priority=f)
    return []
