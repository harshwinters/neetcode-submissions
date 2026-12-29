class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        want = []
        start = 0
        slider = 1
        while start < len(prices):
            for i in range(start, len(prices)):
                want.append(prices[i] - prices[start])
            start += 1
        return max(want)