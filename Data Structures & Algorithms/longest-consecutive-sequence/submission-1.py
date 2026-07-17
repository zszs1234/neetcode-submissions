class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        nums = set(nums)
        longest = 0
        current_streak = 0

        for num in nums:
            current_num = num
            current_streak = 1
            while current_num +1 in nums:
                current_num += 1
                current_streak += 1
            longest = max(longest,current_streak)
        return longest 