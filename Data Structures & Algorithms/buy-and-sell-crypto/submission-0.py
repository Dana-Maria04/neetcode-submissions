class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0 # sell
        right = 1 # buy
        max_profit = 0

        while right < len(prices):
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            else:
                left = right # we found a newer lower price so go striaght to it
            right += 1
        return max_profit