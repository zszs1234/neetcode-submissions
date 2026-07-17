class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        par_map = {'(':')','[':']','{':'}'}
        for char in s:
            if char in par_map:
                stack.append(char)
            else:
                if not stack or par_map[stack.pop()] != char:
                    return False
        return not stack