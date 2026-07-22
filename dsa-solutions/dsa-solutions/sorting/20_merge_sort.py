"""
Problem: Merge Sort
Implement merge sort to sort an array of integers in ascending order.

Approach: Classic divide and conquer. Recursively split the array in
half until each piece has 1 element, then merge sorted halves back
together in order.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
    # [3, 9, 10, 27, 38, 43, 82]
