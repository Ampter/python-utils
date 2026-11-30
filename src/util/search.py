# Different types of searches
# If unsuccessful, all will return -1


import math
from collections.abc import Iterable, Sequence
from typing import Any, Protocol, TypeVar

T = TypeVar("T")


class Comparable(Protocol):
    def __lt__(self, other: Any, /) -> bool: ...


def linear(items: Iterable[T], target: T) -> int:
    """
    Uses linear search to find an element of a given iterable type
    Time complexity is always O(n), least efficient type of search.

    Args:
        items (Iterable[T]): Iterbale in which to find an element
        target (T): Target element to find

    Returns:
        int: The index of the found element, returns -1 if not found

    Measured speed ~1.61 ms on a sorted list of 100,000 integers,
    median of 3 runs.

    """

    # 1. For every item, compare to target
    for index, item in enumerate(items):
        if item == target:
            return index

    return -1


def binary[T: Comparable](items: Sequence[T], target: T) -> int:
    """
    Uses binary search to find target in given iterable type
    Time complexity in best case is O(1), average and worst case is O(log n)
    Usually the fastest search possible.
    Iterable must be sorted

    Measured speed ~0.00126 ms on a sorted list of 100,000 integers,
    median of 3 runs.

    Args:
        items (Iterable[T]): Iterbale in which to find an element
        target (T): Target element to find

    Returns:
        int: The index of the found element, returns -1 if not found

    """

    left = 0
    right = len(items) - 1

    while left <= right:
        # 1. Find the middle of the range
        middle = left + (right - left) // 2

        # 2. If target is more than left, update left
        if items[middle] < target:
            left = middle + 1

        # 3. If target is more than right, update right
        elif items[middle] > target:
            right = middle - 1

        # 4. If both check are false, that means that middle is the index
        else:
            return middle

    # 5. return -1 if not in list
    return -1


def jump[T: Comparable](items: Sequence[T], target: T) -> int:
    """
    Uses jump search to find the target in given iterable type
    Average and worst time complexity is O(sqrt(n)), best is O(1)
    Iterable must be sorted.

    Measured speed ~0.0177 ms on a sorted list of 100,000 integers,
    median of 3 runs.

    Args:
        items (Sequence[T]): Iterbale in which to find target.
        target (T): Target element to find.

    Returns:
        int:  The index of the found element, returns -1 if not found

    """
    n = len(items)
    if n == 0:
        return -1

    step = math.isqrt(n)
    prev = 0

    # 1. Jump ahead in blocks until the end of the block is >= target
    while items[min(step, n) - 1] < target:
        prev = step
        step += math.isqrt(n)
        if prev >= n:
            return -1

    # 2. Use linear search in the offset
    offset = linear(items[prev : min(step, n)], target)
    if offset == -1:
        return -1

    return prev + offset


def interpolation(items: Sequence[int | float], target: float) -> int:
    """
    Uses interpolation search to find the target in given iterable type
    Average time complexity is O(log(log n)), worst time complexity is o(n), best time complexity is O(1)
    Requires a uniform and sorted iterable.
    If a iterbale is uniform, is usually faster then binary search.

    Measured speed ~0.00071 on a uniform, sorted list on 100,000 integers,
    median of 3 runs.
    NOTE: requires a uniform list.

    Args:
        items (Sequence[int | float]): Iterbale in which to find target.
        target (float): Target element to find.

    Returns:
        int:  The index of the found element, returns -1 if not found

    """
    low = 0
    high = len(items) - 1

    while low <= high and items[low] <= target <= items[high]:
        if items[low] == items[high]:
            return low if items[low] == target else -1

        # 1. Estimate the target position proportionally
        pos = low + int(
            ((target - items[low]) * (high - low)) // (items[high] - items[low])
        )

        if items[pos] == target:
            return pos
        elif items[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    return -1
