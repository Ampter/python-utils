# Utils for operations with lists
# TODO: Add more funcs and test for them

import re
from collections.abc import Hashable, Sequence
from typing import Any, Protocol, TypeVar

from .search import binary
from .sort import quick


class Comparable(Protocol):
    def __lt__(self, other: Any, /) -> bool: ...


T = TypeVar("T")


def chunk(item: list, amount: int) -> list[list]:
    """
    Splits a list into chunks.
    list of ([1, 2, 3, 4], 2) will return [[1, 2], [3, 4]]

    Args:
        item (list): The list to chunk
        amount (int): Chunk the list into item

    Returns:
        list: a list containing the chunked list.
    """

    if amount <= 0:
        raise ValueError("amount must be greater than zero")

    chunks = []
    for start in range(0, len(item), amount):
        end = start + amount
        chunks.append(item[start:end])
    return chunks


def slugify(text: str) -> str:
    """
    Takes a string and changes it to a lowercase hyhenated string
    Hello, World will return hello-world

    Args:
        text (str): The text to change

    Returns:
        str: The slugified string
    """

    slugified = re.sub(r"[^a-z0-9]+", "-", text.strip().lower())
    return slugified.strip("-")


def most_common[T: Hashable](items: Sequence[T]) -> int:
    """
    Finds the most common element and returns the index of its first occurrence.
    If several items tie, the one that appears first in the list wins.
    Time complexity is O(n).

    Args:
        items (Sequence[T]): Sequence in which to find the most common element.

    Returns:
        int: Index of the first occurrence of the most common element, returns -1 if the sequence is empty.

    """
    first_index: dict[T, int] = {}
    counts: dict[T, int] = {}

    for index, item in enumerate(items):
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
            first_index[item] = index

    if not counts:
        return -1

    best = max(counts, key=counts.__getitem__)
    return first_index[best]


def average(arr: Sequence[float], round_to: int = 2) -> float:
    """
    Findes the average of all items in a iterable.
    Returns a float rounded to roound_to.

    Args:
        arr (Sequence[T]): Iterable to find the averag of.
        round_to (int): How many decimal places to round to, optional (default: 2).

    Returns:
        float: The average of the given iterable.
    """

    if not arr:
        return 0.0

    sum = 0.0
    length = len(arr)

    for i in range(length):
        sum += arr[i]

    result = round(sum / length, round_to)
    return result


def median(arr: Sequence[float], round_to: int = 2) -> float:
    """
    Returns the median of a given iterable list.
    Sorts using quicksort, then finds the average of the middle values.

    Args:
        arr (Sequence[float]): The list to find the median of.
        round_to (int): Round to how many decimal place, optional (default: 2).

    Returns:
        float: The median of the given iterable, or 0.0 if it is empty.
    """

    if not arr:
        return 0.0

    arr = quick(list(arr))
    length = len(arr)
    left, right = 0, 0

    if length % 2 == 0:
        left = len(arr) // 2 - 1
        right = len(arr) // 2

    elif length % 2 == 1:
        left = len(arr) // 2
        right = len(arr) // 2

    result = round(average([arr[left], arr[right]]), round_to)

    return result


def max_subarray_sum(arr: Sequence[float], round_to: int = 2) -> float:
    """
    Returns the maximum sum of a subarray from a iterable using Kadane's algorithm.

    Args:
        arr (Sequence[float]): Iterable to find the sum to round_to precision.
        round_to (int): Round to how many decimal place, optional (default: 2).

    Returns:
        float: The sum of the subarray tround_to precision.
    """
    if not arr:
        return 0

    current_max = arr[0]
    global_max = arr[0]

    for num in arr[1:]:
        current_max = max(num, current_max + num)
        global_max = max(global_max, current_max)

    return round(global_max, round_to)


def max_subarray_list(arr: Sequence[float]) -> list[float]:
    """
    Return the contiguous subarray with the maximum possible sum using Kadane's algorithm.

    Args:
         arr: A sequence of numeric values to search.


    Returns:
        list: A list containing the elements of the maximum-sum contiguous
    """

    if not arr:
        return []

    current_sum: float = arr[0]
    max_sum: float = arr[0]
    start = end = temp_start = 0

    for i in range(1, len(arr)):
        if arr[i] > current_sum + arr[i]:
            current_sum = arr[i]
            temp_start = i
        else:
            current_sum += arr[i]

        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i

    return list(arr[start : end + 1])


def two_sum_num(arr: Sequence[float], target: float, round_to=2) -> list:
    """
    Returns the numbers that the list has that add up to target.
    round_to (int): Round to how many decimal place, optional (default: 2).

    Args:
        arr (Sequence[float]): Iterable in which to find.
        target (float): Target to find sum.

    Returns:
        list: 2 floats that add up to target.
    """

    if not arr:
        return [-1, -1]

    arr = quick(list(arr))

    for i in range(len(arr)):
        complement = target - arr[i]
        num = binary(arr, complement)

        if num == -1 or num == i:
            continue

        return [round(arr[i], round_to), round(arr[num], round_to)]

    return [-1, -1]


def two_sum_index(arr: Sequence[float], target: int) -> list:
    """
    Returns the indexes of the numbers that the list has that add up to the target number.

    Args:
        arr (Sequence[float]): List in which to find the indexes.
        target (int): Target sun.

    Returns:
        list: The indexes of the two numbers that add up to the target,
        or [-1, -1] if no such pair exists.
    """

    if not arr:
        return [-1, -1]

    seen: dict[float, int] = {}

    for index, value in enumerate(arr):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index

    return [-1, -1]


def all_indexes[T: Comparable](arr: Sequence[T], target: T) -> list[int]:
    """
    Uses binary search to find all indexes of the target in a goven iterable, not just the first.

    Args:
        arr (Sequence[T]): Array in which to find the indexes.
        target (T): Target numbers to find.

    Returns:
        list[int]: A list of all indexes of the target.
    """
    idx = binary(arr, target)
    if idx == -1:
        return []

    left = idx
    while left > 0 and arr[left - 1] == target:
        left -= 1

    right = idx
    while right < len(arr) - 1 and arr[right + 1] == target:
        right += 1

    return list(range(left, right + 1))
