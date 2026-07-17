class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy_idx = 0
        sell_idx = 1
        maxProfit = 0

        for idx in range(1,len(prices)):
            if prices[idx] < prices[buy_idx]:
                buy_idx = idx
                sell_idx = buy_idx
            else:
                sell_idx = idx
            currProfit = max(prices[sell_idx] - prices[buy_idx],0)
            maxProfit = max(currProfit,maxProfit)
        
        return maxProfit

        