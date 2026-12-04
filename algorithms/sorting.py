"""Sorting algorithms implemented from scratch.

Used for DSA lab / analytics comparisons. No Python built-in sort is used
inside the algorithm implementations.
"""

from __future__ import annotations

from typing import Callable, List, TypeVar

from dsa.heap import Heap

T = TypeVar("T")


def _default_key(x):
    return x


def bubble_sort(items: List[T], key: Callable[[T], object] | None = None) -> List[T]:
    arr = list(items)
    key = key or _default_key
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if key(arr[j]) > key(arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def insertion_sort(items: List[T], key: Callable[[T], object] | None = None) -> List[T]:
    arr = list(items)
    key = key or _default_key
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and key(arr[j]) > key(current):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr


def merge_sort(items: List[T], key: Callable[[T], object] | None = None) -> List[T]:
    arr = list(items)
    key = key or _default_key
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key=key)
    right = merge_sort(arr[mid:], key=key)
    return _merge(left, right, key)


def _merge(left: List[T], right: List[T], key) -> List[T]:
    out: List[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    while i < len(left):
        out.append(left[i])
        i += 1
    while j < len(right):
        out.append(right[j])
        j += 1
    return out


def quick_sort(items: List[T], key: Callable[[T], object] | None = None) -> List[T]:
    arr = list(items)
    key = key or _default_key
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    pivot_key = key(pivot)
    less = [x for x in arr if key(x) < pivot_key]
    equal = [x for x in arr if key(x) == pivot_key]
    greater = [x for x in arr if key(x) > pivot_key]
    return quick_sort(less, key=key) + equal + quick_sort(greater, key=key)


def heap_sort(items: List[T], key: Callable[[T], object] | None = None) -> List[T]:
    arr = list(items)
    key = key or _default_key
    heap: Heap[T] = Heap()
    for item in arr:
        heap.push(item, priority=key(item))
    out: List[T] = []
    while heap:
        value = heap.pop()
        if value is not None:
            out.append(value)
    return out
