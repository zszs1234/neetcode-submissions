class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # bottom up DP -> O(n^2)
        LIS = [1] * len(nums)
        for i in range(len(nums)-1,-1,-1): # backwards
            for j in range(i+1,len(nums)):
                if nums[i] < nums[j]:
                    LIS[i] = max(LIS[i], 1 + LIS[j])
        return max(LIS)
        # bottom up DP + binary search -> O(nlogn)
