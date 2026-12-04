import csv
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from src import main as benchmark


class TestMain(unittest.TestCase):
    def test_benchmark_prints_csv(self) -> None:
        output = StringIO()
        with patch.object(benchmark, "SIZES", (10,)), redirect_stdout(output):
            benchmark.main()

        output.seek(0)
        rows = list(csv.DictReader(output))
        self.assertEqual(len(rows), 10)
        self.assertEqual({row["size"] for row in rows}, {"10"})
        self.assertEqual({row["sort"] for row in rows}, {"insertion_sort", "merge_sort"})
        expected_inputs = {"random", "sorted", "reverse", "almost_sorted", "duplicates"}
        self.assertEqual({row["input"] for row in rows}, expected_inputs)
        self.assertEqual({row["repeats"] for row in rows}, {"5"})
