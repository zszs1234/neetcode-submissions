from bisect import bisect_left
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # bottom up DP -> O(n^2)
        # bottom up DP + binary search -> O(nlogn)
        dp = [nums[0]]
        

        LIS = 1
        for i in range(1, len(nums)):
            if dp[-1] < nums[i]:
                dp.append(nums[i])
                LIS += 1
                continue
            
            idx = bisect_left(dp,nums[i])
            dp[idx] = nums[i]
        
        return LIS
