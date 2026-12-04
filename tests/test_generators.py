import random
import unittest

from src.generators import (
    almost_sorted_values,
    duplicate_values,
    random_values,
    reverse_values,
    sorted_values,
)

GENERATORS = (
    random_values,
    sorted_values,
    reverse_values,
    almost_sorted_values,
    duplicate_values,
)


class TestGenerators(unittest.TestCase):

    def test_size(self) -> None:
        for generate in GENERATORS:
            for size in (0, 1, 100):
                with self.subTest(generator=generate.__name__, size=size):
                    self.assertEqual(len(generate(size, seed=42)), size)

    def test_seed(self) -> None:
        for generate in GENERATORS:
            with self.subTest(generator=generate.__name__):
                first = generate(100, seed=42)
                self.assertEqual(first, generate(100, seed=42))
                self.assertNotEqual(first, generate(100, seed=43))

    def test_global_random_state_is_unchanged(self) -> None:
        state = random.getstate()
        for generate in GENERATORS:
            generate(100, seed=42)
        self.assertEqual(random.getstate(), state)

    def test_sorted_and_reverse(self) -> None:
        numbers = random_values(100, seed=42)
        self.assertEqual(sorted_values(100, seed=42), sorted(numbers))
        self.assertEqual(reverse_values(100, seed=42), sorted(numbers, reverse=True))

    def test_almost_sorted(self) -> None:
        numbers = almost_sorted_values(100, seed=42)
        ordered = sorted_values(100, seed=42)
        self.assertEqual(sorted(numbers), ordered)
        inversions = sum(
            left > right
            for index, left in enumerate(numbers)
            for right in numbers[index + 1:]
        )
        self.assertGreater(inversions, 0)
        self.assertLessEqual(inversions, 5)

    def test_many_duplicates(self) -> None:
        numbers = duplicate_values(100, seed=42)
        self.assertLessEqual(len(set(numbers)), 5)

    def test_negative_size(self) -> None:
        for generate in GENERATORS:
            with (
                self.subTest(generator=generate.__name__),
                self.assertRaises(ValueError),
            ):
                generate(-1, seed=42)
