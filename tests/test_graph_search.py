"""Tests for BFS/DFS/A* and flood fill."""

from algorithms.graph_search import bfs, dfs, astar
from algorithms.flood_fill import flood_fill_grid


def test_bfs_finds_shortest_path_on_open_grid():
    # 3x3 open grid, path length should be Manhattan+1 = 5
    path = bfs((0, 0), (2, 2), lambda x, y: True, 3, 3)
    assert path[0] == (0, 0)
    assert path[-1] == (2, 2)
    assert len(path) == 5


def test_dfs_finds_a_path():
    path = dfs((0, 0), (2, 2), lambda x, y: True, 3, 3)
    assert path[0] == (0, 0)
    assert path[-1] == (2, 2)
    # DFS not guaranteed shortest, but must be valid
    for a, b in zip(path, path[1:]):
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def test_astar_avoids_obstacle_and_is_shortest():
    blocked = {(1, 0), (1, 1)}  # wall forcing detour
    def passable(x, y):
        return (x, y) not in blocked
    path = astar((0, 0), (2, 0), passable, 3, 3)
    assert path[0] == (0, 0)
    assert path[-1] == (2, 0)
    assert (1, 0) not in path
    assert (1, 1) not in path
    # valid 4-connected path
    for a, b in zip(path, path[1:]):
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
    assert len(path) == 7  # shortest detour around the wall


def test_no_path_returns_empty():
    def passable(x, y):
        return not (x == 1)  # vertical wall splitting
    assert bfs((0, 0), (2, 0), passable, 3, 1) == []
    assert astar((0, 0), (2, 0), passable, 3, 1) == []


def test_flood_fill_grid():
    # 3x3 where center column is blocked
    blocked = {(1, 0), (1, 1), (1, 2)}
    filled = flood_fill_grid(3, 3, (0, 0), lambda x, y: (x, y) not in blocked, lambda x, y: None)
    assert (0, 0) in filled
    assert (0, 2) in filled
    assert (2, 2) not in filled  # other side of wall
    assert len(filled) == 3
