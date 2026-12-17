# Counter gives O(n log k). Bucket sort gives O(n), because a count can never be more than n.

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


def top_k_frequent_bucket(nums: list[int], k: int) -> list[int]:
    count: dict[int, int] = {}
    for n in nums:
        count[n] = count.get(n, 0) + 1

    # buckets[i] = numbers that appear exactly i times
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for n, c in count.items():
        buckets[c].append(n)

    result: list[int] = []
    for c in range(len(buckets) - 1, 0, -1):  # highest count first
        for n in buckets[c]:
            result.append(n)
            if len(result) == k:
                return result
    return result


if __name__ == "__main__":
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert top_k_frequent([4, 4, 5, 5, 5, 6], 1) == [5]
    assert top_k_frequent_bucket([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert top_k_frequent_bucket([1], 1) == [1]
    assert top_k_frequent_bucket([4, 4, 5, 5, 5, 6], 1) == [5]
    print("all tests passed")
