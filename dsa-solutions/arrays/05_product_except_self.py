"""
Problem: Product of Array Except Self
Given an array `nums`, return an array `answer` such that answer[i] is
equal to the product of all elements of nums except nums[i].
Must be solved without using division, in O(n).

Approach: Build a prefix-product array and a suffix-product array
(computed in-place to save space), multiply them together.

Time Complexity: O(n)
Space Complexity: O(1) extra (excluding output array)
"""


def product_except_self(nums):
    n = len(nums)
    answer = [1] * n

    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer


if __name__ == "__main__":
    print(product_except_self([1, 2, 3, 4]))   # [24, 12, 8, 6]
    print(product_except_self([-1, 1, 0, -3, 3]))  # [0, 0, 9, 0, 0]
