class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: # based case
            return 0
        
        nums = set(nums) # hashSet
        longest = 0

        for num in nums:
            curr_num = num
            curr_streak = 1
                
            while curr_num + 1 in nums:
                curr_num += 1
                curr_streak += 1
                
            longest = max(longest, curr_streak)

        return longest