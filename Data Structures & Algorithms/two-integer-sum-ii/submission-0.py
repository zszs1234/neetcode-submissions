class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 1
        right = len(numbers)

        while left <= right:
            if numbers[left-1] + numbers[right-1] < target:
                left += 1
            elif numbers[left-1] + numbers[right-1] > target:
                right -= 1
            else:# numbers[left] + numbers[right] == target
                return [left, right]