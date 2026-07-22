"""
Problem: Best Time to Buy and Sell Stock
Given an array `prices` where prices[i] is the stock price on day i,
find the maximum profit from a single buy and single sell.

Approach: Track the minimum price seen so far; at each step compute the
profit if we sold today and update the max profit.

Time Complexity: O(n)
Space Complexity: O(1)
"""


def max_profit(prices):
    min_price = float("inf")
    best_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        best_profit = max(best_profit, price - min_price)
    return best_profit


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # 5
    print(max_profit([7, 6, 4, 3, 1]))     # 0
