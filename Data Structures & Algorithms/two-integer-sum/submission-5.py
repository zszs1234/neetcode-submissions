class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_dict = {}
        for i, element in enumerate(nums):
            diff = target - element
            if element in map_dict:
                return [map_dict[element],i]
            map_dict[diff] = i
        

        