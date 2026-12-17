from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """
    Finds the k most frequent elements in the list.

    Args:
        nums (list[int]): A list of integers.
        k (int): The number of top frequent elements to return.

    Returns:
        list[int]: A list containing the k most frequent elements.
    """

    count = Counter(nums)
    return [item for item, _ in count.most_common(k)]


if __name__ == "__main__":
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    print("all tests passed")