"""
Problem: Contains Duplicate
Given an integer array, return True if any value appears at least twice.

Approach: Use a hash set to track seen numbers. If a number is already
in the set, a duplicate exists.

Time Complexity: O(n)
Space Complexity: O(n)
"""


def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))  # True
    print(contains_duplicate([1, 2, 3, 4]))  # False
