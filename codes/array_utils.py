def find_second_largest(arr: list[int]) -> int:
    """
    Find the second largest element in an array.

    Args:
        arr (list[int]): A list of integers.

    Returns:
        int: The second largest integer in the list.

    Raises:
        ValueError: If the list has fewer than 2 unique elements.
    """
    if len(arr) < 2:
        raise ValueError("Array must contain at least two unique elements.")

    first, second = float('-inf'), float('-inf')
    for number in arr:
        if number > first:
            first, second = number, first
        elif first > number > second:
            second = number

    if second == float('-inf'):
        raise ValueError("Array must contain at least two unique elements.")

    return second
