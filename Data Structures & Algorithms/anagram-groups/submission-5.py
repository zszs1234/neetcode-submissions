class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output_list = []
        mapping_dict = defaultdict(tuple)


        for each in strs:
            sorted_key = tuple(sorted(each))
            if sorted_key in mapping_dict:
                mapping_dict[sorted_key].append(each)
            else:
                mapping_dict[sorted_key] = [each]
        
        for each in mapping_dict.values():
            output_list.append(each)
        
        return output_list