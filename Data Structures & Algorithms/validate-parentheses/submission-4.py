class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        l = dict()
        l["("] = ")"
        l["["] = "]"
        l["{"] = "}"
        for c in s:
            if c in l:
                stack.append(c)
            elif len(stack) <= 0 or l[stack.pop()] != c:
                return False
        return True if len(stack) == 0 else False