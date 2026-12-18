class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        l = {"(": ")", "[": "]", "{": "}"}
        for c in s:
            if c in l:
                stack.append(c)
            elif not stack or l[stack.pop()] != c:
                return False
        return not stack