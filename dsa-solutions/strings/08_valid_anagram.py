"""
Problem: Valid Anagram
Given two strings `s` and `t`, return True if `t` is an anagram of `s`.

Approach: Count character frequencies in both strings and compare.
(Using collections.Counter for clarity.)

Time Complexity: O(n)
Space Complexity: O(1) (bounded alphabet size)
"""

from collections import Counter


def is_anagram(s, t):
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))  # True
    print(is_anagram("rat", "car"))          # False
