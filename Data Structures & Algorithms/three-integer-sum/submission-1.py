class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        
        for num_idx,num in enumerate(nums):
            if num_idx > 0 and nums[num_idx] == nums[num_idx - 1]:
                continue
            diff =  - num
            i = num_idx + 1
            j = len(nums) - 1
            while i < j:
                if nums[i] + nums[j] > diff:
                    j -= 1
                elif nums[i] + nums[j] < diff:
                    i += 1
                else:
                    res.append([num,nums[i],nums[j]])
                    i += 1
                    while i < j and nums[i] == nums[i-1]:
                        i += 1

        return res
