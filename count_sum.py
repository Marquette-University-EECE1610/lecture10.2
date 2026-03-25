"""
Rules:
- Predict output before running.
- Implement TODOs without AI.
- Use asserts to debug (one failing assert at a time).
"""

from __future__ import annotations


def count_even_values(values: list[int]) -> int:
    """
    Return the number of even integers in values.

    Example:
        count_even_values([3, 4, 8, 9]) -> 2
    """
    # TODO: implement
    count = 0

    for value in values:
        # TODO: if value is even, increase count
        pass

    return count


def sum_positive_values(values: list[int]) -> int:
    """
    Return the sum of only the positive values in the list.

    Example:
        sum_positive_values([3, -2, 5, 0, -1]) -> 8
    """
    # TODO: implement
    total = 0

    for value in values:
        # TODO: add only positive values
        pass

    return total


# Stretch 1
def average_positive_values(values: list[int]) -> float:
    """
    Return the average of positive values in values.

    If there are no positive values, return 0.0.

    Example:
        average_positive_values([3, -2, 5, 0, -1]) -> 4.0
        average_positive_values([-1, -2, 0]) -> 0.0
    """
    pass


# Stretch 2
def get_positive_values(values: list[int]) -> list[int]:
    """
    Return a list containing only the positive values from values.

    Example:
        get_positive_values([3, -2, 5, 0, -1]) -> [3, 5]
        get_positive_values([-1, -2, 0]) -> []
    """
    pass


# Stretch 3
def count_increases(values: list[int]) -> int:
    """
    Return how many times a value is greater than the previous value.

    Example:
        count_increases([1, 2, 2, 3, 1]) -> 2  # 2>1 and 3>2
        count_increases([5, 4, 3]) -> 0
    """
    pass


def main() -> None:
    sample_numbers = [3, 7, -2, 8, 0, 5, -1, 4]

    # Prediction questions (write answers BEFORE running):
    # 1) len(sample_numbers) = ?
    # 2) sample_numbers[0] = ?
    # 3) sample_numbers[-1] = ?
    # 4) sample_numbers[2:6] = ?
    # 5) Is 8 in sample_numbers? Is 10 in sample_numbers?

    print("Sample list:", sample_numbers)
    print("Length:", len(sample_numbers))
    print("First value:", sample_numbers[0])
    print("Last value:", sample_numbers[-1])
    print("Slice [2:6]:", sample_numbers[2:6])
    print("Is 8 in the list?", 8 in sample_numbers)
    print("Is 10 in the list?", 10 in sample_numbers)

    print("Count of even values:", count_even_values(sample_numbers))
    print("Sum of positive values:", sum_positive_values(sample_numbers))

    # Known-answer tests
    assert count_even_values([2, 4, 6]) == 3
    assert count_even_values([1, 3, 5]) == 0
    assert count_even_values([]) == 0
    assert sum_positive_values([1, 2, 3]) == 6
    assert sum_positive_values([-1, -2, 0]) == 0
    assert sum_positive_values([]) == 0

    print("All tests passed.")


if __name__ == "__main__":
    main()
