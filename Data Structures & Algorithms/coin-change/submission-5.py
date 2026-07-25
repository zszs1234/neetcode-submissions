class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # bottom up DP: start from amount = 0
        dp = [math.inf] * (amount+1) # default values of math.inf
        dp[0] = 0 # if amount = 0, then return 0

        for i in range(1,amount+1): # 1,2,...,amount
            for coin in coins: # try each coin
                if i - coin >= 0: # try coin with smaller value than current amount i
                    dp[i] = min(dp[i],1 + dp[i-coin])
        
        return dp[amount] if dp[amount] != math.inf else -1 # edge case

        
        