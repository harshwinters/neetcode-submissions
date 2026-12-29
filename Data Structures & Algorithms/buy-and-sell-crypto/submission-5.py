class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        start = 0
        slider = 1
        while slider < len(prices):
            if prices[start] < prices[slider]:
                profit = prices[slider] - prices[start]
                if profit > maxprofit:
                    maxprofit = profit
            else:
                start = slider
            slider += 1
        return maxprofit