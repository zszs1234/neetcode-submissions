class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_subarray = curr_subarray = - math.inf
        
        for num in nums:
            curr_subarray = max(curr_subarray+num,num)
            max_subarray = max(max_subarray,curr_subarray)
        
        return max_subarray


