"""
Problem: Bubble Sort
Implement bubble sort to sort an array of integers in ascending order.

Approach: Repeatedly step through the array, swapping adjacent elements
if they are in the wrong order. Stop early if a full pass makes no swaps
(the array is already sorted).

Time Complexity: O(n^2) worst case, O(n) best case (already sorted)
Space Complexity: O(1)
"""


def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))
    # [11, 12, 22, 25, 34, 64, 90]
