import random
import unittest

from util.list import (
    all_indexes,
    average,
    chunk,
    max_subarray_list,
    max_subarray_sum,
    median,
    most_common,
    slugify,
    two_sum_index,
    two_sum_num,
)


class ChunkTests(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(chunk([], 2), [])

    def test_even_chunks(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_uneven_last_chunk(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_chunk_size_of_one(self):
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_chunk_size_equal_to_length(self):
        self.assertEqual(chunk([1, 2, 3], 3), [[1, 2, 3]])

    def test_chunk_size_larger_than_length(self):
        self.assertEqual(chunk([1, 2], 5), [[1, 2]])

    def test_preserves_duplicates_and_types(self):
        self.assertEqual(chunk(["a", "a", "b"], 2), [["a", "a"], ["b"]])

    def test_does_not_modify_the_original_list(self):
        items = [1, 2, 3, 4]
        chunk(items, 2)
        self.assertEqual(items, [1, 2, 3, 4])

    def test_non_positive_amount_raises(self):
        for amount in (0, -1):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    chunk([1, 2, 3], amount)


class SlugifyTests(unittest.TestCase):
    def test_documented_example(self):
        self.assertEqual(slugify("Hello, World"), "hello-world")

    def test_lowercases(self):
        self.assertEqual(slugify("HELLO"), "hello")

    def test_strips_surrounding_whitespace(self):
        self.assertEqual(slugify("  Hello World  "), "hello-world")

    def test_replaces_punctuation(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_collapses_repeated_separators(self):
        self.assertEqual(slugify("Hello   --   World"), "hello-world")

    def test_keeps_hyphens(self):
        self.assertEqual(slugify("already-slugged"), "already-slugged")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_only_punctuation(self):
        self.assertEqual(slugify("!!!"), "")


class MostCommonTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(most_common([]), -1)

    def test_single_element(self):
        self.assertEqual(most_common([42]), 0)

    def test_clear_winner(self):
        self.assertEqual(most_common([1, 2, 2, 3]), 1)

    def test_returns_first_occurrence_index(self):
        self.assertEqual(most_common([5, 5, 2, 2, 2]), 2)

    def test_tie_goes_to_element_seen_first(self):
        self.assertEqual(most_common([3, 3, 2, 2, 1]), 0)

    def test_all_unique_returns_first_index(self):
        self.assertEqual(most_common(["a", "b", "c"]), 0)

    def test_strings(self):
        self.assertEqual(most_common("abca"), 0)

    def test_hashable_tuples(self):
        self.assertEqual(most_common([(1, 2), (3, 4), (1, 2)]), 0)

    def test_random_sequences_match_a_simple_count(self):
        rng = random.Random(20261201)
        for _ in range(100):
            items = [rng.randint(0, 5) for _ in range(rng.randint(0, 30))]
            with self.subTest(items=items):
                if not items:
                    self.assertEqual(most_common(items), -1)
                    continue

                counts = {item: items.count(item) for item in items}
                expected = max(counts.values())
                self.assertEqual(items[most_common(items)], max(counts, key=counts.get))
                self.assertEqual(items.count(items[most_common(items)]), expected)


class AverageTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(average([]), 0.0)

    def test_single_element(self):
        self.assertEqual(average([42]), 42.0)

    def test_integers(self):
        self.assertEqual(average([1, 2, 3]), 2.0)

    def test_floats(self):
        self.assertEqual(average([1.5, 2.5, 3.5]), 2.5)

    def test_negative_values(self):
        self.assertEqual(average([-1, -2, -3]), -2.0)

    def test_rounds_by_default(self):
        self.assertEqual(average([1, 2, 2]), 1.67)

    def test_custom_round_to(self):
        self.assertEqual(average([1.234, 2.345], round_to=1), 1.8)

    def test_accepts_other_sequences(self):
        self.assertEqual(average((1, 2, 3)), 2.0)
        self.assertEqual(average(range(1, 5)), 2.5)

    def test_random_values(self):
        rng = random.Random(20261202)
        for _ in range(100):
            items = [rng.uniform(-100.0, 100.0) for _ in range(rng.randint(1, 40))]
            with self.subTest(items=items):
                self.assertEqual(average(items), round(sum(items) / len(items), 2))


class MedianTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(median([]), 0.0)

    def test_single_element(self):
        self.assertEqual(median([42]), 42.0)

    def test_odd_length(self):
        self.assertEqual(median([3, 1, 2]), 2.0)

    def test_even_length(self):
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_already_sorted(self):
        self.assertEqual(median([1, 2, 3, 4, 5]), 3.0)

    def test_duplicates(self):
        self.assertEqual(median([5, 5, 5]), 5.0)

    def test_negative_values(self):
        self.assertEqual(median([-5, -1, -3]), -3.0)

    def test_floats(self):
        self.assertEqual(median([1.1, 2.2, 3.3]), 2.2)

    def test_custom_round_to(self):
        self.assertEqual(median([1.24, 2.26], round_to=1), 1.8)

    def test_does_not_modify_the_original_sequence(self):
        items = [3, 1, 2]
        median(items)
        self.assertEqual(items, [3, 1, 2])

    def test_accepts_other_sequences(self):
        self.assertEqual(median((1, 2, 3)), 2.0)

    def test_random_values(self):
        rng = random.Random(20261203)
        for _ in range(100):
            items = [rng.uniform(-100.0, 100.0) for _ in range(rng.randint(1, 40))]
            with self.subTest(items=items):
                ordered = sorted(items)
                middle = len(ordered) // 2
                if len(ordered) % 2 == 0:
                    middle_values = [ordered[middle - 1], ordered[middle]]
                else:
                    middle_values = [ordered[middle]]
                expected = round(sum(middle_values) / len(middle_values), 2)
                self.assertEqual(median(items), expected)


class MaxSubarraySumTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(max_subarray_sum([]), 0)

    def test_single_positive_element(self):
        self.assertEqual(max_subarray_sum([5]), 5)

    def test_single_negative_element(self):
        self.assertEqual(max_subarray_sum([-5]), -5)

    def test_all_negative_values(self):
        self.assertEqual(max_subarray_sum([-2, -3, -1, -5]), -1)

    def test_whole_array_is_best(self):
        self.assertEqual(max_subarray_sum([1, 2, 3, 4]), 10)

    def test_leetcode_example(self):
        self.assertEqual(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)

    def test_zeros(self):
        self.assertEqual(max_subarray_sum([0, 0, 0]), 0)

    def test_floats(self):
        self.assertEqual(max_subarray_sum([1.5, -1.0, 2.25]), 2.75)

    def test_custom_round_to(self):
        self.assertEqual(max_subarray_sum([1.11, 2.22], round_to=1), 3.3)

    def test_random_values(self):
        rng = random.Random(20261204)
        for _ in range(100):
            items = [rng.randint(-20, 20) for _ in range(rng.randint(1, 20))]
            with self.subTest(items=items):
                self.assertEqual(max_subarray_sum(items), max_subarray_sum_brute(items))


class MaxSubarrayListTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(max_subarray_list([]), [])

    def test_single_element(self):
        self.assertEqual(max_subarray_list([7]), [7])
        self.assertEqual(max_subarray_list([-7]), [-7])

    def test_all_negative_values(self):
        self.assertEqual(max_subarray_list([-2, -3, -1, -5]), [-1])

    def test_whole_array_is_best(self):
        self.assertEqual(max_subarray_list([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_leetcode_example(self):
        self.assertEqual(
            max_subarray_list([-2, 1, -3, 4, -1, 2, 1, -5, 4]),
            [4, -1, 2, 1],
        )

    def test_leading_negative_values(self):
        self.assertEqual(max_subarray_list([-2, 1, 2]), [1, 2])

    def test_trailing_negative_values(self):
        self.assertEqual(max_subarray_list([1, 2, -1]), [1, 2])

    def test_zeros(self):
        self.assertEqual(max_subarray_list([0, 0, 0]), [0])

    def test_floats(self):
        self.assertEqual(max_subarray_list([1.5, -2.0, 2.5, 1.0]), [2.5, 1.0])

    def test_does_not_modify_the_original_sequence(self):
        items = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        max_subarray_list(items)
        self.assertEqual(items, [-2, 1, -3, 4, -1, 2, 1, -5, 4])

    def test_random_values_sum_matches_max_subarray_sum(self):
        rng = random.Random(20261205)
        for _ in range(100):
            items = [rng.randint(-20, 20) for _ in range(rng.randint(1, 20))]
            with self.subTest(items=items):
                result = max_subarray_list(items)
                self.assertEqual(sum(result), max_subarray_sum_brute(items))


class TwoSumNumTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(two_sum_num([], 10), [-1, -1])

    def test_simple_pair(self):
        self.assertEqual(two_sum_num([2, 7, 11, 15], 9), [2, 7])

    def test_unsorted_input(self):
        self.assertEqual(two_sum_num([3, 2, 4], 6), [2, 4])

    def test_duplicate_values(self):
        self.assertEqual(two_sum_num([3, 3], 6), [3, 3])

    def test_negative_values(self):
        self.assertEqual(two_sum_num([-3, 4, 3, 90], 0), [-3, 3])

    def test_no_pair(self):
        self.assertEqual(two_sum_num([1, 2, 3], 7), [-1, -1])

    def test_single_element_cannot_pair_with_itself(self):
        self.assertEqual(two_sum_num([1], 2), [-1, -1])

    def test_floats(self):
        self.assertEqual(two_sum_num([1.5, 2.5], 4), [1.5, 2.5])

    def test_does_not_modify_the_original_sequence(self):
        items = [3, 2, 4]
        two_sum_num(items, 6)
        self.assertEqual(items, [3, 2, 4])


class TwoSumIndexTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(two_sum_index([], 10), [-1, -1])

    def test_simple_pair(self):
        self.assertEqual(two_sum_index([2, 7, 11, 15], 9), [0, 1])

    def test_unsorted_input_returns_original_indexes(self):
        self.assertEqual(two_sum_index([3, 2, 4], 6), [1, 2])

    def test_duplicate_values(self):
        self.assertEqual(two_sum_index([3, 3], 6), [0, 1])

    def test_negative_values(self):
        self.assertEqual(two_sum_index([-3, 4, 3, 90], 0), [0, 2])

    def test_no_pair(self):
        self.assertEqual(two_sum_index([1, 2, 3], 7), [-1, -1])

    def test_single_element_cannot_pair_with_itself(self):
        self.assertEqual(two_sum_index([1], 2), [-1, -1])

    def test_floats(self):
        self.assertEqual(two_sum_index([1.5, 2.5], 4), [0, 1])

    def test_does_not_modify_the_original_sequence(self):
        items = [3, 2, 4]
        two_sum_index(items, 6)
        self.assertEqual(items, [3, 2, 4])

    def test_random_values(self):
        rng = random.Random(20261206)
        for _ in range(100):
            items = [rng.randint(-20, 20) for _ in range(rng.randint(0, 20))]
            target = rng.randint(-30, 30)
            with self.subTest(items=items, target=target):
                result = two_sum_index(items, target)
                expected = two_sum_index_brute(items, target)
                if expected == [-1, -1]:
                    self.assertEqual(result, [-1, -1])
                else:
                    self.assertNotEqual(result, [-1, -1])
                    self.assertEqual(items[result[0]] + items[result[1]], target)
                    self.assertNotEqual(result[0], result[1])


class AllIndexesTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(all_indexes([], 1), [])

    def test_single_match(self):
        self.assertEqual(all_indexes([1, 2, 3], 2), [1])

    def test_multiple_matches(self):
        self.assertEqual(all_indexes([1, 2, 2, 2, 3], 2), [1, 2, 3])

    def test_first_element(self):
        self.assertEqual(all_indexes([1, 1, 2, 3], 1), [0, 1])

    def test_last_element(self):
        self.assertEqual(all_indexes([1, 2, 3, 3], 3), [2, 3])

    def test_all_elements_match(self):
        self.assertEqual(all_indexes([5, 5, 5], 5), [0, 1, 2])

    def test_missing_target(self):
        self.assertEqual(all_indexes([1, 2, 3], 4), [])
        self.assertEqual(all_indexes([1, 2, 3], 0), [])

    def test_single_element(self):
        self.assertEqual(all_indexes([42], 42), [0])
        self.assertEqual(all_indexes([42], 7), [])

    def test_strings(self):
        self.assertEqual(all_indexes(["a", "b", "b", "c"], "b"), [1, 2])

    def test_accepts_other_sequences(self):
        self.assertEqual(all_indexes((1, 2, 2, 3), 2), [1, 2])


def max_subarray_sum_brute(items):
    best = items[0]
    for start in range(len(items)):
        total = 0
        for end in range(start, len(items)):
            total += items[end]
            best = max(best, total)
    return best


def two_sum_index_brute(items, target):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] + items[j] == target:
                return [i, j]
    return [-1, -1]


if __name__ == "__main__":
    unittest.main()
