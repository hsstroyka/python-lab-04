import csv
import sys
from collections.abc import Callable
from statistics import median
from time import perf_counter

from .constants import REPEATS, SEED, SIZES
from .generators import (
    almost_sorted_values,
    duplicate_values,
    random_values,
    reverse_values,
    sorted_values,
)
from .sorting import insertion_sort, merge_sort


def median_time(sort: Callable[[list[int]], list[int]], numbers: list[int]) -> float:
    times = []
    for _ in range(REPEATS):
        copy = numbers.copy()
        start = perf_counter()
        sort(copy)
        times.append(perf_counter() - start)
    return median(times)


def main() -> None:
    generators = (
        ("random", random_values),
        ("sorted", sorted_values),
        ("reverse", reverse_values),
        ("almost_sorted", almost_sorted_values),
        ("duplicates", duplicate_values),
    )
    sorts = (insertion_sort, merge_sort)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["size", "input", "sort", "repeats", "seed", "median_seconds"])

    for size in SIZES:
        for input_name, generate in generators:
            numbers = generate(size, SEED)
            for sort in sorts:
                seconds = median_time(sort, numbers)
                writer.writerow(
                    [size, input_name, sort.__name__, REPEATS, SEED, f"{seconds:.9f}"]
                )


if __name__ == "__main__":
    main()
