"""
Problem: Longest Substring Without Repeating Characters
Given a string `s`, find the length of the longest substring without
repeating characters.

Approach: Sliding window with a set. Expand the right pointer; when a
duplicate is found, shrink from the left until the duplicate is removed.

Time Complexity: O(n)
Space Complexity: O(min(n, charset size))
"""


def length_of_longest_substring(s):
    seen = set()
    left = 0
    best = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    print(length_of_longest_substring("abcabcbb"))  # 3
    print(length_of_longest_substring("bbbbb"))     # 1
    print(length_of_longest_substring("pwwkew"))    # 3
