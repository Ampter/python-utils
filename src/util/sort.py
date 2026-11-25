# Implements different sorting algorithms
# Only takes in lists


def bubble(arr: list) -> list:
    if arr == []:
        return arr
    swapped = True
    length = len(arr)

    while swapped:
        swapped = False

        for i in range(length - 1):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True

        length -= 1

    return arr


def selection(arr: list) -> list:
    if arr == []:
        return arr
    length = len(arr)

    for i in range(length - 1):
        min_index = i

        for j in range(i + 1, length):
            if arr[j] < arr[min_index]:
                min_index = j

        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def insertion(arr: list) -> list:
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
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick(arr: list) -> list:
    if arr == []:
        return arr

    length = len(arr)

    stack = [(0, length - 1)]

    while stack != []:
        low, high = stack.pop()

        if low < high:
            pivot_index = partition(arr, low, high)

            if pivot_index - 1 > low:
                stack.append((low, pivot_index - 1))

            if pivot_index + 1 < high:
                stack.append((pivot_index + 1, high))

    return arr
