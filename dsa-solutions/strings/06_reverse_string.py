"""
Problem: Reverse String
Reverse the characters of a string in-place (given as a list of characters).

Approach: Two-pointer swap from both ends toward the middle.

Time Complexity: O(n)
Space Complexity: O(1)
"""


def reverse_string(chars):
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return chars


if __name__ == "__main__":
    print(reverse_string(list("hello")))   # ['o','l','l','e','h']
    print(reverse_string(list("Hannah")))  # ['h','a','n','n','a','H']
