"""
Problem: Move Zeroes
Given an array `nums`, move all 0's to the end while maintaining the
relative order of the non-zero elements. Do it in-place.

Approach: Use two pointers. `write` tracks the position to place the next
non-zero element. After placing all non-zero elements, fill the rest with 0.

Time Complexity: O(n)
Space Complexity: O(1)
"""


def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums


if __name__ == "__main__":
    print(move_zeroes([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]
    print(move_zeroes([0]))               # [0]
