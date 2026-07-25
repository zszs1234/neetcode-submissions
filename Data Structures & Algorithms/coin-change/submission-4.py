class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # bottom up DP: start from amount = 0
        dp = [math.inf] * (amount+1)
        dp[0] = 0

        for i in range(1,amount+1): # 1,2,...,amount
            for coin in coins:
                if i - coin >= 0:
                    dp[i] = min(dp[i],1+dp[i-coin])
        
        return dp[amount] if dp[amount] != math.inf else -1

        
        