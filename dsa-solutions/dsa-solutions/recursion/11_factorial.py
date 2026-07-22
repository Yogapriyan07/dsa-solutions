"""
Problem: Factorial of a Number
Compute n! using recursion.

Approach: Base case n = 0 or 1 returns 1. Otherwise n * factorial(n - 1).

Time Complexity: O(n)
Space Complexity: O(n) (call stack)
"""


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    print(factorial(5))   # 120
    print(factorial(0))   # 1
    print(factorial(7))   # 5040
