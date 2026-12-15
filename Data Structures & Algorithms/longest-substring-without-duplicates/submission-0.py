class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        n = len(s)
        if n == 0:
            return 0
        l, r = 0, 0
        length = 1

        while r < n:
            if s[r] not in seen:
                seen.add(s[r])
                r += 1
                length = max(length, r - l)
            else:
                seen.remove(s[l])
                l += 1
        return length