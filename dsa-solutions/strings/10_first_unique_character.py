"""
Problem: First Unique Character in a String
Given a string `s`, find the index of the first non-repeating character.
Return -1 if none exists.

Approach: Count frequency of each character, then scan the string in
order and return the first character with frequency 1.

Time Complexity: O(n)
Space Complexity: O(1) (bounded alphabet size)
"""

from collections import Counter


def first_uniq_char(s):
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    print(first_uniq_char("leetcode"))      # 0
    print(first_uniq_char("loveleetcode"))  # 2
    print(first_uniq_char("aabb"))          # -1
