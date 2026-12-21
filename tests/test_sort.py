import random
import unittest
from typing import TYPE_CHECKING, Any

from util.sort import (
    bubble,
    counting,
    insertion,
    merge,
    merge_array,
    min_max_sweep_sort,
    partition,
    quick,
    radix,
    selection,
    swap,
)

if TYPE_CHECKING:
    _Base = unittest.TestCase
else:
    _Base = object


class SortAlgorithmTests(_Base):
    @staticmethod
    def algorithm(items: list[Any], /) -> list[Any]:
        raise NotImplementedError

    def sort(self, items):
        return self.algorithm(list(items))

    def test_empty_list(self):
        self.assertEqual(self.sort([]), [])

    def test_single_element(self):
        self.assertEqual(self.sort([42]), [42])

    def test_two_elements_swapped(self):
        self.assertEqual(self.sort([2, 1]), [1, 2])

    def test_already_sorted(self):
        items = [1, 2, 3, 4, 5]
        self.assertEqual(self.sort(items), items)

    def test_reverse_sorted(self):
        self.assertEqual(self.sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_duplicates(self):
        self.assertEqual(self.sort([3, 1, 3, 2, 1, 3]), [1, 1, 2, 3, 3, 3])

    def test_negative_values(self):
        self.assertEqual(self.sort([0, -1, 5, -10, 3]), [-10, -1, 0, 3, 5])

    def test_floats(self):
        self.assertEqual(self.sort([2.5, -1.0, 0.0, 3.25]), [-1.0, 0.0, 2.5, 3.25])

    def test_strings(self):
        self.assertEqual(
            self.sort(["banana", "apple", "cherry"]),
            ["apple", "banana", "cherry"],
        )

    def test_random_integers(self):
        rng = random.Random(20261124)
        for _ in range(100):
            items = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
            with self.subTest(items=items):
                self.assertEqual(self.sort(items), sorted(items))

    def test_random_floats(self):
        rng = random.Random(20261125)
        for _ in range(100):
            items = [rng.uniform(-100.0, 100.0) for _ in range(rng.randint(0, 40))]
            with self.subTest(items=items):
                self.assertEqual(self.sort(items), sorted(items))


class BubbleSortTests(SortAlgorithmTests, unittest.TestCase):
    algorithm = staticmethod(bubble)


class SelectionSortTests(SortAlgorithmTests, unittest.TestCase):
    algorithm = staticmethod(selection)


class InsertionSortTests(SortAlgorithmTests, unittest.TestCase):
    algorithm = staticmethod(insertion)


class MergeSortTests(SortAlgorithmTests, unittest.TestCase):
    algorithm = staticmethod(merge)


class QuickSortTests(SortAlgorithmTests, unittest.TestCase):
    algorithm = staticmethod(quick)


class RadixSortTests(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(radix([]), [])

    def test_single_element(self):
        self.assertEqual(radix([42]), [42])

    def test_already_sorted(self):
        self.assertEqual(radix([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(radix([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_duplicates(self):
        self.assertEqual(radix([3, 1, 3, 2, 1, 3]), [1, 1, 2, 3, 3, 3])

    def test_multi_digit_numbers(self):
        self.assertEqual(
            radix([170, 45, 75, 90, 802, 24, 2, 66]),
            [2, 24, 45, 66, 75, 90, 170, 802],
        )

    def test_all_zeros(self):
        self.assertEqual(radix([0, 0, 0]), [0, 0, 0])

    def test_random_non_negative_integers(self):
        rng = random.Random(20261126)
        for _ in range(100):
            items = [rng.randint(0, 99999) for _ in range(rng.randint(0, 40))]
            with self.subTest(items=items):
                self.assertEqual(radix(list(items)), sorted(items))


class MergeArrayTests(unittest.TestCase):
    def test_both_empty(self):
        self.assertEqual(merge_array([], []), [])

    def test_left_empty(self):
        self.assertEqual(merge_array([], [1, 2, 3]), [1, 2, 3])

    def test_right_empty(self):
        self.assertEqual(merge_array([1, 2, 3], []), [1, 2, 3])

    def test_equal_lengths(self):
        self.assertEqual(merge_array([1, 3, 5], [2, 4, 6]), [1, 2, 3, 4, 5, 6])

    def test_unequal_lengths(self):
        self.assertEqual(merge_array([1, 2, 3, 4], [5]), [1, 2, 3, 4, 5])
        self.assertEqual(merge_array([1], [2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_duplicates(self):
        self.assertEqual(merge_array([1, 2, 2], [2, 2, 3]), [1, 2, 2, 2, 2, 3])

    def test_strings(self):
        self.assertEqual(
            merge_array(["apple", "cherry"], ["banana"]),
            ["apple", "banana", "cherry"],
        )


class PartitionTests(unittest.TestCase):
    def assert_partitioned(self, arr, low, high):
        pivot = arr[high]
        index = partition(arr, low, high)
        self.assertEqual(arr[index], pivot)
        for value in arr[low:index]:
            self.assertLessEqual(value, pivot)
        for value in arr[index + 1 : high + 1]:
            self.assertGreaterEqual(value, pivot)
        return index

    def test_partition_of_full_list(self):
        self.assert_partitioned([3, 1, 4, 1, 5, 9, 2, 6], 0, 7)

    def test_partition_with_sorted_list(self):
        self.assert_partitioned([1, 2, 3, 4, 5], 0, 4)

    def test_partition_with_reverse_sorted_list(self):
        self.assert_partitioned([5, 4, 3, 2, 1], 0, 4)

    def test_partition_with_duplicates(self):
        self.assert_partitioned([4, 4, 2, 4, 1], 0, 4)

    def test_partition_single_element(self):
        arr = [7]
        self.assertEqual(partition(arr, 0, 0), 0)
        self.assertEqual(arr, [7])

    def test_partition_subrange_leaves_outside_untouched(self):
        arr = [99, 98, 3, 1, 2, 97, 96]
        self.assert_partitioned(arr, 2, 4)
        self.assertEqual(arr[:2], [99, 98])
        self.assertEqual(arr[5:], [97, 96])


class CountingTests(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(counting([], 1), [])

    def test_orders_by_least_significant_digit(self):
        arr = [170, 45, 75, 90, 802, 24, 2, 66]
        self.assertEqual(
            counting(arr, 1),
            [170, 90, 802, 2, 24, 45, 75, 66],
        )

    def test_orders_by_tens_digit(self):
        arr = [170, 45, 75, 90, 802, 24, 2, 66]
        self.assertEqual(
            counting(arr, 10),
            [802, 2, 24, 45, 66, 170, 75, 90],
        )

    def test_exp_larger_than_values_preserves_order(self):
        arr = [5, 3, 1, 4, 2]
        self.assertEqual(counting(arr, 1000), arr)

    def test_duplicates(self):
        self.assertEqual(counting([11, 21, 11, 21], 1), [11, 21, 11, 21])


class SwapTests(unittest.TestCase):
    def test_swaps_two_positions(self):
        elements = [1, 2, 3, 4]
        swap(elements, 0, 3)
        self.assertEqual(elements, [4, 2, 3, 1])

    def test_swaps_adjacent_positions(self):
        elements = [1, 2, 3]
        swap(elements, 1, 2)
        self.assertEqual(elements, [1, 3, 2])

    def test_swapping_same_position_is_a_no_op(self):
        elements = [1, 2, 3]
        swap(elements, 1, 1)
        self.assertEqual(elements, [1, 2, 3])

    def test_swaps_strings(self):
        elements = ["a", "b", "c"]
        swap(elements, 0, 2)
        self.assertEqual(elements, ["c", "b", "a"])


class MinMaxSweepSortTests(unittest.TestCase):
    def sort(self, items, **kwargs):
        elements = list(items)
        result = min_max_sweep_sort(elements, **kwargs)
        self.assertIs(result, elements)
        return elements

    def test_empty_list(self):
        self.assertEqual(self.sort([]), [])

    def test_single_element(self):
        self.assertEqual(self.sort([42]), [42])

    def test_already_sorted(self):
        self.assertEqual(self.sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(self.sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_duplicates(self):
        self.assertEqual(self.sort([3, 1, 3, 2, 1, 3]), [1, 1, 2, 3, 3, 3])

    def test_negative_values(self):
        self.assertEqual(self.sort([0, -1, 5, -10, 3]), [-10, -1, 0, 3, 5])

    def test_strings(self):
        self.assertEqual(
            self.sort(["banana", "apple", "cherry"]),
            ["apple", "banana", "cherry"],
        )

    def test_custom_key(self):
        self.assertEqual(
            self.sort(["bbb", "a", "cc"], get_value=len), ["a", "cc", "bbb"]
        )

    def test_custom_key_with_tuples(self):
        items = [(1, "c"), (2, "a"), (3, "b")]
        self.assertEqual(
            self.sort(items, get_value=lambda item: item[1]),
            [(2, "a"), (3, "b"), (1, "c")],
        )

    def test_random_integers(self):
        rng = random.Random(20261127)
        for _ in range(100):
            items = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
            with self.subTest(items=items):
                self.assertEqual(self.sort(items), sorted(items))

    def test_random_floats(self):
        rng = random.Random(20261128)
        for _ in range(100):
            items = [rng.uniform(-100.0, 100.0) for _ in range(rng.randint(0, 40))]
            with self.subTest(items=items):
                self.assertEqual(self.sort(items), sorted(items))


if __name__ == "__main__":
    unittest.main()
