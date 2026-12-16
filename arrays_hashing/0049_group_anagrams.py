# Complexity : O(n · k log k) time, where n is the number of words and k is the longest word length, because each word gets sorted. Space is O(n · k).
def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    Groups anagrams from the given list of strings.

    Args:
        strs (list[str]): A list of strings to be grouped.

    Returns:
        list[list[str]]: A list of lists, where each inner list contains anagrams.
    """
    anagrams = {}
    for s in strs:
        # Sort the string to use as a key
        key = "".join(sorted(s))
        if key not in anagrams:
            anagrams[key] = []
        anagrams[key].append(s)
    return list(anagrams.values())


"""
Another solution: 

    A faster key, O(n · k): instead of sorting, count the 26 letters and use that count as the key:
    count = [0] * 26
    for c in s:
        count[ord(c) - ord("a")] += 1
    key = tuple(count)   # lists can't be dict keys, tuples can
"""

if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(g) for g in result) == [
        ["ate", "eat", "tea"],
        ["bat"],
        ["nat", "tan"],
    ]
    assert group_anagrams([""]) == [[""]]
    assert group_anagrams(["a"]) == [["a"]]
    print("all tests passed")
