import unittest
from typing import Any

from src.generators import random_values
from src.sorting import insertion_sort, merge_sort


class TestSorting(unittest.TestCase):

    def test_empty_and_single(self) -> None:
        for sort in (insertion_sort, merge_sort):
            for numbers in ([], [7]):
                with self.subTest(sort=sort.__name__, numbers=numbers):
                    result = sort(numbers)
                    self.assertEqual(result, numbers)
                    self.assertIsNot(result, numbers)

    def test_sorted_and_reverse(self) -> None:
        for sort in (insertion_sort, merge_sort):
            for numbers in ([1, 2, 3, 4], [4, 3, 2, 1]):
                with self.subTest(sort=sort.__name__, numbers=numbers):
                    self.assertEqual(sort(numbers), [1, 2, 3, 4])

    def test_duplicates_and_negative_numbers(self) -> None:
        for sort in (insertion_sort, merge_sort):
            with self.subTest(sort=sort.__name__):
                numbers = [2, -3, 0, 2, -3, -1]
                self.assertEqual(sort(numbers), [-3, -3, -1, 0, 2, 2])
                self.assertEqual(numbers, [2, -3, 0, 2, -3, -1])

    def test_random_lists_match_builtin(self) -> None:
        for sort in (insertion_sort, merge_sort):
            for seed in range(5):
                with self.subTest(sort=sort.__name__, seed=seed):
                    numbers = random_values(100, seed)
                    expected = sorted(numbers)
                    self.assertEqual(sort(numbers), expected)

    def test_invalid_input(self) -> None:
        bad_inputs: list[Any] = [(2, 1), "abc", [1, "2"], [1.5], [True]]
        for sort in (insertion_sort, merge_sort):
            for numbers in bad_inputs:
                with (
                    self.subTest(sort=sort.__name__, numbers=numbers),
                    self.assertRaises(TypeError),
                ):
                    sort(numbers)
