class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        max_so_far_reverse = [0] * len(prices)
        max_so_far_reverse[len(prices)-1] = prices[-1]
        for i in range(len(prices) - 2, -1, -1):
            max_so_far_reverse[i] = max(prices[i], max_so_far_reverse[i + 1])

        for i in range(len(prices)):
            max_profit = max(max_profit, max_so_far_reverse[i] - prices[i])
        return max_profit
        