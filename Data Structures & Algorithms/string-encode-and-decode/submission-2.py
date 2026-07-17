class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            str_len = len(s)
            res += str(str_len) + "#" + s
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0 # where we are in the encoded long string

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j]) # string length
            i = j+1 # each str starts right after #
            j = i + length
            res.append(s[i:j])
            i = j

        return res
