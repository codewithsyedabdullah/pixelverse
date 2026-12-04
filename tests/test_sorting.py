"""Tests for algorithms/sorting.py."""

from algorithms.sorting import bubble_sort, insertion_sort, merge_sort, quick_sort, heap_sort


def _cases():
    return [
        [],
        [1],
        [3, 1, 2],
        [5, 4, 3, 2, 1],
        [2, 2, 1, 3, 1],
        [-1, 5, -3, 2, 0],
    ]


def test_sorts_match_python_sorted():
    funcs = [bubble_sort, insertion_sort, merge_sort, quick_sort, heap_sort]
    for fn in funcs:
        for data in _cases():
            assert fn(data) == sorted(data)


def test_sort_with_key():
    data = ["bb", "a", "cccc", "ddd"]
    funcs = [bubble_sort, insertion_sort, merge_sort, quick_sort, heap_sort]
    for fn in funcs:
        assert fn(data, key=len) == sorted(data, key=len)
