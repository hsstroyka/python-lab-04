from random import Random

from .constants import DUPLICATE_LIMIT, SWAP_DIVISOR


def _check_size(size: int) -> None:
    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер не может быть отрицательным")


def random_values(size: int, seed: int | None = None) -> list[int]:
    _check_size(size)
    rng = Random(seed)
    return [rng.randint(-size, size) for _ in range(size)]


def sorted_values(size: int, seed: int | None = None) -> list[int]:
    return sorted(random_values(size, seed))


def reverse_values(size: int, seed: int | None = None) -> list[int]:
    return sorted(random_values(size, seed), reverse=True)


def almost_sorted_values(size: int, seed: int | None = None) -> list[int]:
    numbers = sorted_values(size, seed)
    if size < 2:
        return numbers

    rng = Random(seed)
    for _ in range(max(1, size // SWAP_DIVISOR)):
        index = rng.randrange(size - 1)
        numbers[index], numbers[index + 1] = numbers[index + 1], numbers[index]
    return numbers


def duplicate_values(size: int, seed: int | None = None) -> list[int]:
    _check_size(size)
    rng = Random(seed)
    return [rng.randint(-DUPLICATE_LIMIT, DUPLICATE_LIMIT) for _ in range(size)]
