"""
Problem: Group Anagrams
Given an array of strings, group the anagrams together.

Approach: For each string, sort its characters to form a canonical key.
Strings with the same key are anagrams of each other; group them
using a hash map (key -> list of original strings).

Time Complexity: O(n * k log k), where k = max string length
Space Complexity: O(n * k)
"""

from collections import defaultdict


def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        groups[key].append(s)
    return list(groups.values())


if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    for group in result:
        print(group)
    # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
