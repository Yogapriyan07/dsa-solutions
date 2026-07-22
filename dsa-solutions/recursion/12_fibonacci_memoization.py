"""
Problem: Fibonacci Number (with Memoization)
Compute the nth Fibonacci number efficiently using recursion + memoization.

Approach: Plain recursion re-solves the same subproblems many times
(exponential time). Storing already-computed results in a dictionary
(memo) avoids recomputation.

Time Complexity: O(n)
Space Complexity: O(n)
"""


def fibonacci(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    print(fibonacci(10))  # 55
    print(fibonacci(20))  # 6765
