class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        r=0
        x=prices[0]
        for i in range(1,len(prices)):
            if prices[i]<x:
                x=prices[i]
            else:
                r+=prices[i]-x
                x=prices[i]
        return r