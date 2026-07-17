class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_dict = {}#defaultdict(int)
        freq = [[] for i in range(len(nums) + 1)]
        for element in nums:
            count_dict[element] = 1 + count_dict.get(element,0)

        for element, cnt in count_dict.items():
            freq[cnt].append(element)

        res = []

        for i in range(len(freq) - 1, 0 , -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
                

            