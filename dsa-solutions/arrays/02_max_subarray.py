"""
Problem: Maximum Subarray (Kadane's Algorithm)
Given an integer array, find the contiguous subarray with the largest sum
and return that sum.

Approach: Track the running sum; reset it whenever it drops below the
current element. Keep a running best.

Time Complexity: O(n)
Space Complexity: O(1)
"""


def max_subarray(nums):
    best = nums[0]
    current = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)
        best = max(best, current)
    return best


if __name__ == "__main__":
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(max_subarray([1]))                              # 1
    print(max_subarray([5, 4, -1, 7, 8]))                 # 23
