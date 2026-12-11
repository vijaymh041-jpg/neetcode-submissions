class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result=0
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                if prices[j]>prices[i] and prices[j]-prices[i]>result:
                    result=prices[j]-prices[i]

        return result
        