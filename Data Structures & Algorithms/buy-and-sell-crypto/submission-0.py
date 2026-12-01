class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        lowestPrice = 101
        for i in prices:
            lowestPrice = min(lowestPrice, i)
            maxProfit = max(maxProfit, i - lowestPrice)
        return maxProfit



        