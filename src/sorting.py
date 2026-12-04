def _check_numbers(numbers: list[int]) -> None:
    if not isinstance(numbers, list) or any(
        type(number) is not int for number in numbers
    ):
        raise TypeError("Ожидается список целых чисел")


def insertion_sort(numbers: list[int]) -> list[int]:
    _check_numbers(numbers)
    result = numbers.copy()

    for index in range(1, len(result)):
        current = result[index]
        position = index

        while position > 0 and result[position - 1] > current:
            result[position] = result[position - 1]
            position -= 1

        result[position] = current

    return result


def merge_sort(numbers: list[int]) -> list[int]:
    _check_numbers(numbers)
    return _merge_sort(numbers)


def _merge_sort(numbers: list[int]) -> list[int]:
    if len(numbers) <= 1:
        return numbers.copy()

    middle = len(numbers) // 2
    left = _merge_sort(numbers[:middle])
    right = _merge_sort(numbers[middle:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    result = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result
