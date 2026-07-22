"""
Problem: Subarray Sum Equals K
Given an integer array `nums` and an integer `k`, return the total number
of contiguous subarrays whose sum equals k.

Approach: Maintain a running prefix sum and a hash map counting how many
times each prefix sum has occurred. For each new prefix sum, check if
(prefix_sum - k) has been seen before -- if so, that many subarrays end
at the current index with sum k.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from collections import defaultdict


def subarray_sum(nums, k):
    prefix_counts = defaultdict(int)
    prefix_counts[0] = 1
    prefix_sum = 0
    result = 0

    for num in nums:
        prefix_sum += num
        result += prefix_counts[prefix_sum - k]
        prefix_counts[prefix_sum] += 1

    return result


if __name__ == "__main__":
    print(subarray_sum([1, 1, 1], 2))      # 2
    print(subarray_sum([1, 2, 3], 3))      # 2
