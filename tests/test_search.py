import random
import unittest

from util.search import binary, interpolation, jump, linear


class LinearSearchTests(unittest.TestCase):
    def test_finds_each_element(self):
        items = [3, 1, 4, 5, 9, 2, 6, 7]
        for index, target in enumerate(items):
            with self.subTest(target=target):
                self.assertEqual(linear(items, target), index)

    def test_returns_first_occurrence_for_duplicates(self):
        self.assertEqual(linear([1, 2, 2, 2, 3], 2), 1)

    def test_returns_minus_one_when_missing(self):
        self.assertEqual(linear([1, 3, 5, 7], 4), -1)
        self.assertEqual(linear([1, 3, 5, 7], 0), -1)
        self.assertEqual(linear([1, 3, 5, 7], 8), -1)

    def test_empty_collection(self):
        self.assertEqual(linear([], 1), -1)

    def test_supports_general_iterables(self):
        self.assertEqual(linear((4, 5, 6), 5), 1)
        self.assertEqual(linear(range(10, 15), 12), 2)
        self.assertEqual(linear(iter([7, 8, 9]), 9), 2)
        self.assertEqual(linear("hello", "l"), 2)

    def test_single_element(self):
        self.assertEqual(linear([42], 42), 0)
        self.assertEqual(linear([42], 7), -1)


class BinarySearchTests(unittest.TestCase):
    def test_finds_each_element(self):
        items = [2, 4, 6, 8, 10, 12, 14]
        for target in items:
            with self.subTest(target=target):
                index = binary(items, target)
                self.assertNotEqual(index, -1)
                self.assertEqual(items[index], target)

    def test_finds_boundaries(self):
        items = [2, 4, 6, 8, 10]
        self.assertEqual(binary(items, 2), 0)
        self.assertEqual(binary(items, 10), 4)

    def test_returns_minus_one_when_between_elements(self):
        self.assertEqual(binary([2, 4, 6, 8], 5), -1)

    def test_returns_minus_one_below_minimum(self):
        self.assertEqual(binary([2, 4, 6, 8], 1), -1)

    def test_returns_minus_one_above_maximum(self):
        self.assertEqual(binary([2, 4, 6, 8], 9), -1)

    def test_empty_collection(self):
        self.assertEqual(binary([], 1), -1)

    def test_single_element(self):
        self.assertEqual(binary([42], 42), 0)
        self.assertEqual(binary([42], 7), -1)

    def test_returns_a_valid_occurrence_for_duplicates(self):
        items = [1, 2, 2, 2, 3]
        index = binary(items, 2)
        self.assertNotEqual(index, -1)
        self.assertEqual(items[index], 2)


class JumpSearchTests(unittest.TestCase):
    def test_finds_each_element_for_various_sizes(self):
        for size in range(1, 26):
            items = list(range(0, size * 3, 3))
            for target in items:
                with self.subTest(size=size, target=target):
                    index = jump(items, target)
                    self.assertNotEqual(index, -1)
                    self.assertEqual(items[index], target)

    def test_finds_boundaries(self):
        items = [2, 4, 6, 8, 10, 12, 14]
        self.assertEqual(jump(items, 2), 0)
        self.assertEqual(jump(items, 14), 6)

    def test_returns_minus_one_when_between_elements(self):
        self.assertEqual(jump([2, 4, 6, 8, 10], 7), -1)

    def test_returns_minus_one_below_minimum(self):
        self.assertEqual(jump([2, 4, 6, 8, 10], 1), -1)

    def test_returns_minus_one_above_maximum(self):
        self.assertEqual(jump([2, 4, 6, 8, 10], 11), -1)

    def test_empty_collection(self):
        self.assertEqual(jump([], 1), -1)

    def test_single_element(self):
        self.assertEqual(jump([42], 42), 0)
        self.assertEqual(jump([42], 7), -1)

    def test_returns_a_valid_occurrence_for_duplicates(self):
        items = [1, 2, 2, 2, 3]
        index = jump(items, 2)
        self.assertNotEqual(index, -1)
        self.assertEqual(items[index], 2)


class InterpolationSearchTests(unittest.TestCase):
    def test_finds_each_element_in_uniform_integers(self):
        items = [10, 20, 30, 40, 50, 60, 70]
        for target in items:
            with self.subTest(target=target):
                index = interpolation(items, target)
                self.assertNotEqual(index, -1)
                self.assertEqual(items[index], target)

    def test_finds_each_element_in_uniform_floats(self):
        items = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
        for target in items:
            with self.subTest(target=target):
                index = interpolation(items, target)
                self.assertNotEqual(index, -1)
                self.assertEqual(items[index], target)

    def test_finds_each_element_in_uniform_negative_values(self):
        items = [-20, -15, -10, -5, 0, 5]
        for target in items:
            with self.subTest(target=target):
                index = interpolation(items, target)
                self.assertNotEqual(index, -1)
                self.assertEqual(items[index], target)

    def test_returns_minus_one_when_between_elements(self):
        self.assertEqual(interpolation([10, 20, 30, 40], 25), -1)

    def test_returns_minus_one_below_minimum(self):
        self.assertEqual(interpolation([10, 20, 30, 40], 5), -1)

    def test_returns_minus_one_above_maximum(self):
        self.assertEqual(interpolation([10, 20, 30, 40], 45), -1)

    def test_empty_collection(self):
        self.assertEqual(interpolation([], 1), -1)

    def test_single_element(self):
        self.assertEqual(interpolation([42], 42), 0)
        self.assertEqual(interpolation([42], 7), -1)

    def test_all_equal_values(self):
        self.assertEqual(interpolation([5, 5, 5, 5], 5), 0)
        self.assertEqual(interpolation([5, 5, 5, 5], 4), -1)


class SearchAgreementTests(unittest.TestCase):
    def test_sorted_unique_searches_agree(self):
        items = list(range(0, 100, 7))
        targets = [-1, 0, 7, 21, 50, 63, 91, 98]
        for target in targets:
            with self.subTest(target=target):
                expected = linear(items, target)
                self.assertEqual(binary(items, target), expected)
                self.assertEqual(jump(items, target), expected)

    def test_uniform_searches_agree(self):
        items = list(range(0, 200, 5))
        targets = list(range(-5, 196, 5))
        for target in targets:
            with self.subTest(target=target):
                expected = linear(items, target)
                self.assertEqual(binary(items, target), expected)
                self.assertEqual(jump(items, target), expected)
                self.assertEqual(interpolation(items, target), expected)


class RandomizedSearchTests(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(20261124)

    def sorted_unique_items(self, max_size=50):
        size = self.rng.randint(0, max_size)
        return sorted(self.rng.sample(range(-100, 101), size))

    def targets_for(self, items, extra=10):
        targets = list(items)
        targets.extend(self.rng.randint(-120, 120) for _ in range(extra))
        self.rng.shuffle(targets)
        return targets

    def test_binary_matches_linear_on_random_sorted_unique_lists(self):
        for _ in range(100):
            items = self.sorted_unique_items()
            for target in self.targets_for(items):
                with self.subTest(items=items, target=target):
                    self.assertEqual(binary(items, target), linear(items, target))

    def test_jump_matches_linear_on_random_sorted_unique_lists(self):
        for _ in range(100):
            items = self.sorted_unique_items()
            for target in self.targets_for(items):
                with self.subTest(items=items, target=target):
                    self.assertEqual(jump(items, target), linear(items, target))

    def test_uniform_searches_agree_on_random_sequences(self):
        for _ in range(100):
            size = self.rng.randint(0, 100)
            start = self.rng.randint(-100, 100)
            step = self.rng.randint(1, 10)
            items = [start + step * index for index in range(size)]

            targets = []
            if items:
                targets.extend(self.rng.sample(items, min(len(items), 10)))
            targets.extend(
                start + step * self.rng.randint(-2, size + 2) for _ in range(10)
            )
            targets.extend(
                self.rng.randint(start - 20, start + step * max(size, 1) + 20)
                for _ in range(10)
            )

            for target in targets:
                with self.subTest(items=items, target=target):
                    expected = linear(items, target)
                    self.assertEqual(binary(items, target), expected)
                    self.assertEqual(jump(items, target), expected)
                    self.assertEqual(interpolation(items, target), expected)

    def test_binary_and_jump_handle_random_duplicates(self):
        for _ in range(100):
            size = self.rng.randint(0, 60)
            items = sorted(self.rng.randint(-20, 20) for _ in range(size))
            targets = list(items)
            targets.extend(self.rng.randint(-25, 25) for _ in range(15))
            self.rng.shuffle(targets)

            for target in targets:
                with self.subTest(items=items, target=target):
                    expected = linear(items, target)
                    for search in (binary, jump):
                        index = search(items, target)
                        if expected == -1:
                            self.assertEqual(index, -1)
                        else:
                            self.assertNotEqual(index, -1)
                            self.assertEqual(items[index], target)


if __name__ == "__main__":
    unittest.main()
