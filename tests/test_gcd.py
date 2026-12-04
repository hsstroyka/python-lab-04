import unittest
from math import gcd
from typing import Any

from src.gcd import gcd_iterative, gcd_recursive


class TestGcd(unittest.TestCase):

    def test_positive_arguments(self) -> None:
        for find_gcd in (gcd_iterative, gcd_recursive):
            for a, b in ((54, 24), (35, 18), (8, 8), (24, 54)):
                with self.subTest(function=find_gcd.__name__, a=a, b=b):
                    self.assertEqual(find_gcd(a, b), gcd(a, b))

    def test_zero_and_negative_arguments(self) -> None:
        for find_gcd in (gcd_iterative, gcd_recursive):
            for a, b in ((0, 0), (0, 12), (-12, 0), (-54, 24), (-54, -24)):
                with self.subTest(function=find_gcd.__name__, a=a, b=b):
                    self.assertEqual(find_gcd(a, b), gcd(a, b))

    def test_invalid_arguments(self) -> None:
        bad_pairs: list[tuple[Any, Any]] = [("12", 3), (12, 3.0), (True, 3)]
        for find_gcd in (gcd_iterative, gcd_recursive):
            for a, b in bad_pairs:
                with (
                    self.subTest(function=find_gcd.__name__, a=a, b=b),
                    self.assertRaises(TypeError),
                ):
                    find_gcd(a, b)
