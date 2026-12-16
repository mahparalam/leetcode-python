def contains_duplicate(nums: list[int]) -> bool:
    """
    Checks if the given list of integers contains any duplicates.

    Args:
        nums (list[int]): A list of integers.

    Returns:
        bool: True if there are duplicates, False otherwise.
    """
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    print("all tests passed")
