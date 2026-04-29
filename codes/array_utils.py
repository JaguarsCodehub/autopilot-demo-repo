def binary_search(arr: list[int], target: int) -> int:
    """
    Perform binary search on a sorted array to find the index of the target.

    Args:
        arr (list[int]): A sorted list of integers.
        target (int): The integer to search for.

    Returns:
        int: The index of the target if found, otherwise -1.
    """
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1