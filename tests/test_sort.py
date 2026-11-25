import random
import unittest

from util.sort import bubble, insertion, merge, quick, selection


class SortAlgorithmTests:
    algorithm = None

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


if __name__ == "__main__":
    unittest.main()
