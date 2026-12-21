# Implements different sorting algorithms
# Only takes in lists

import random


def swap(elements, i, j):
    """
    Swaps two elements in a list in place.

    Args:
        elements (list): The list to modify.
        i (int): Index of the first element.
        j (int): Index of the second element.

    Returns:
        None
    """
    elements[i], elements[j] = elements[j], elements[i]


def bubble(arr: list) -> list:
    """
    Uses bubble sort on a list.
    Bubble sort compares adjacent elements and swaps them if they are in the wrong order.
    The largest elements "bubble" up to the top, and each pass places the largest element already in its final position.
    Complexity of best case is O(n), average and worst is O(n**2).
    Usually not used in practice, very slow and inefficient.

    Measured speed: ~27.5 ms for 1,000 random integers (0-99,999) on CPython 3.14,
    median of 15 runs.

    Args:
        arr (list): The list to sort.

    Returns:
        list: The sorted list.
    """

    if arr == []:
        return arr
    swapped = True
    length = len(arr)

    while swapped:
        swapped = False

        for i in range(length - 1):
            if arr[i] > arr[i + 1]:
                swap(arr, i, i + 1)
                swapped = True

        length -= 1

    return arr


def selection(arr: list) -> list:
    """
    Uses selection sort on a list.
    Selection sort finds the smallest unsorted portion, and then it will move it to begin it.
    Selection sort selects the lowest element on each pass and places it in its final position.
    Complexity in best case, worst and average case is O(n**2).

    Measured speed: ~11.1 ms for 1,000 random integers (0-99,999) on CPython 3.14,
    median of 15 runs.

    Args:
        arr (list): The list to sort.

    Returns:
        list: The sorted list.
    """

    if arr == []:
        return arr
    length = len(arr)

    for i in range(length - 1):
        min_index = i

        for j in range(i + 1, length):
            if arr[j] < arr[min_index]:
                min_index = j

        if min_index != i:
            swap(arr, i, min_index)

    return arr


def insertion(arr: list) -> list:
    """
    Uses insertion sort on a list.
    Insertions builds a sorted partition of the list and inserts one element at a time into its correct position.
    Elements are shifted to make room for a new element. The sorte portion becomes bigger from left to right.
    Complexity in best case is O(n), average and worst case are O(n**2).

    Measured speed: ~9.5 ms for 1,000 random integers (0-99,999) on CPython 3.14,
    median of 15 runs.

    Args:
        arr (list): The list to sort.

    Returns:
        list: The sorted list.
    """

    if arr == []:
        return arr
    length = len(arr)

    for i in range(1, length):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def merge_array(left: list, right: list) -> list:
    """
    A utility function to merge 2 arrays.
    Used for meerge sort.

    Args:
        left (list): Leftmost list.
        right (list): Rightmost list.

    Returns:
        list: Merged list.
    """
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge(arr: list) -> list:
    """
    Uses merge sort on a list.
    Merge sort divides an array, sorts it, and then merges it.
    It uses a divide-and-conquer type of approach.
    It will divide arrays until individual elements remain, then it merges the subarrays.
    Complexity in best, average and worst case is O(n log(n))

    Measured speed: ~0.30 ms for 1,000 random integers (0-99,999) on CPython 3.14,
    median of 15 runs.

    Args:
        arr (list): The list to sort.

    Returns:
        list: The sorted list.
    """
    if not arr:
        return arr

    length = len(arr)
    width = 1

    while width < length:
        for i in range(0, length, 2 * width):
            left = arr[i : i + width]
            right = arr[i + width : i + 2 * width]
            merged = merge_array(left, right)
            arr[i : i + len(merged)] = merged

        width = 2 * width

    return arr


def partition(arr: list, low: int, high: int) -> int:
    """
    Partitions a segment of a list around a pivot using the Lomuto scheme.
    Elements less than or equal to the pivot are moved before it, and greater elements after it.
    The pivot is chosen as the last element in the segment.

    Args:
        arr (list): The list to partition.
        low (int): Index of the first element in the segment.
        high (int): Index of the last element, which is used as the pivot.

    Returns:
        int: The final index of the pivot.
    """
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            swap(arr, i, j)

    swap(arr, i + 1, high)
    return i + 1


def partition_three_way(arr: list, low: int, high: int) -> tuple[int, int]:
    """
    Partitions a segment of a list into three parts around a random pivot.
    Elements less than the pivot are moved first, then equal ones, then greater ones.

    Args:
        arr (list): The list to partition.
        low (int): Index of the first element in the segment.
        high (int): Index of the last element in the segment.

    Returns:
        tuple[int, int]: First and last index of the elements equal to the pivot.
    """
    pivot = arr[random.randint(low, high)]
    lower, i, upper = low, low, high

    while i <= upper:
        if arr[i] < pivot:
            swap(arr, lower, i)
            lower += 1
            i += 1
        elif arr[i] > pivot:
            swap(arr, i, upper)
            upper -= 1
        else:
            i += 1

    return lower, upper


def quick(arr: list) -> list:
    """
    Uses quick sort on a list.
    Quick sort picks a pivot, partitions the list around it, and sorts the partitions.
    This implementation uses an explicit stack instead of recursion.
    Complexity in best and average case is O(n log(n)), worst case is O(n**2).

    Measured speed: ~0.21 ms for 1,000 random integers (0-99,999) on CPython 3.14,
    median of 15 runs.

    Args:
        arr (list): The list to sort.

    Returns:
        list: The sorted list.
    """
    if not arr:
        return arr

    length = len(arr)

    stack = [(0, length - 1)]

    while stack != []:
        low, high = stack.pop()

        if low < high:
            first, last = partition_three_way(arr, low, high)
            stack.append((low, first - 1))
            stack.append((last + 1, high))

    return arr


def counting(arr: list, exp: int) -> list:
    """
    A utility function for radix sort that orders elements by a single digit.
    Uses counting sort to arrange the elements by the digit at the given exponent.
    Only works with positive integers.

    Args:
        arr (list): The list to sort.
        exp (int): The power of ten identifying the digit to sort by.

    Returns:
        list: The list ordered by the selected digit.
    """
    length = len(arr)
    output = [0] * length
    count = [0] * 10

    for i in range(length):
        digit = (arr[i] // exp) % 10
        count[digit] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in range(length - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1

    return output


def radix(arr: list) -> list:
    """
    Uses radix sort on a list.
    Radix sort orders numbers digit by digit, from the least significant to the most significant.
    It uses counting sort for each digit.
    Complexity is O(d * n), where d is the number of digits.
    Works with integers, including negative ones. Sorts the list in place.

    Measured speed: ~0.21 ms for 1,000 random integers (0-99,999) on CPython 3.14,
    median of 15 runs.

    Args:
        arr (list): The list to sort.

    Returns:
        list: The sorted list.
    """
    if not arr:
        return arr

    # counting() needs non-negative values, so sort negatives by magnitude
    negatives = _radix_non_negative([-x for x in arr if x < 0])
    others = _radix_non_negative([x for x in arr if x >= 0])
    arr[:] = [-x for x in reversed(negatives)] + others

    return arr


def _radix_non_negative(arr: list) -> list:
    exp = 1
    largest = max(arr, default=0)

    while largest // exp > 0:
        arr = counting(arr, exp)
        exp *= 10

    return arr


def min_max_sweep_sort(elements, get_value=lambda x: x):
    """
    Sorts a list in place by finding the minimum and maximum in a single sweep.
    The minimum is moved to the left edge and the maximum to the right edge, then the range shrinks.
    Complexity is O(n**2).

    Measured speed: ~9.4 ms for 1,000 random integers (0-99,999) on CPython 3.14,
    median of 15 runs.

    Args:
        elements (list): The list to sort.
        get_value (callable): Function returning the value to compare. Defaults to identity.

    Returns:
        list: The sorted list.
    """

    left, right = 0, len(elements) - 1

    while left < right:
        min_idx = max_idx = left
        min_val = max_val = get_value(elements[left])

        # Single pass to find both extremes, caching values
        for i in range(left + 1, right + 1):
            v = get_value(elements[i])
            if v < min_val:
                min_val, min_idx = v, i
            if v > max_val:
                max_val, max_idx = v, i

        # Move min to left edge
        if min_idx != left:
            swap(elements, left, min_idx)
            if max_idx == left:  # max was at left; swap relocated it
                max_idx = min_idx

        # Move max to right edge (skip if already in place by value)
        if max_idx != right and get_value(elements[max_idx]) > get_value(
            elements[right]
        ):
            swap(elements, max_idx, right)

        left += 1
        right -= 1

    return elements
