"""
Problem: Implement pow(x, n)
Compute x raised to the power n using recursion, efficiently.

Approach: Use "fast power" / divide and conquer:
  x^n = (x^(n//2))^2            if n is even
  x^n = x * (x^(n//2))^2        if n is odd
Handle negative n by computing 1 / x^(-n).

Time Complexity: O(log n)
Space Complexity: O(log n) (call stack)
"""


def my_pow(x, n):
    if n < 0:
        return 1 / my_pow(x, -n)
    if n == 0:
        return 1
    half = my_pow(x, n // 2)
    if n % 2 == 0:
        return half * half
    return half * half * x


if __name__ == "__main__":
    print(my_pow(2.0, 10))   # 1024.0
    print(my_pow(2.0, -2))   # 0.25
    print(my_pow(2.1, 3))    # ~9.261
