"""
Problem: Subsets (Power Set)
Given an array of unique integers, return all possible subsets.

Approach: Backtracking recursion. At each index, branch into two paths:
include the current element, or skip it. Collect a subset once all
indices are processed.

Time Complexity: O(2^n)
Space Complexity: O(2^n) for storing all subsets
"""


def subsets(nums):
    result = []

    def backtrack(index, current):
        if index == len(nums):
            result.append(current[:])
            return
        # Exclude nums[index]
        backtrack(index + 1, current)
        # Include nums[index]
        current.append(nums[index])
        backtrack(index + 1, current)
        current.pop()

    backtrack(0, [])
    return result


if __name__ == "__main__":
    print(subsets([1, 2, 3]))
    # [[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
