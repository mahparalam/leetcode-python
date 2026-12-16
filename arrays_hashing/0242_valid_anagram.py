def is_anagram(s: str, t: str) -> bool:
    """
    Determines if two strings are anagrams of each other.

    Args:
        s (str): The first string.
        t (str): The second string.

    Returns:
        bool: True if the strings are anagrams, False otherwise.
    """
    if len(s) != len(t):
        return False

    count = {}
    for char in s:
        count[char] = count.get(char, 0) + 1

    for char in t:
        if char not in count or count[char] == 0:
            return False
        count[char] -= 1

    return True

if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    print("all tests passed")