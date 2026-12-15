class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        n = len(s)
        l, r = 0, 0
        length = 0

        while r < n:
            if s[r] not in seen:
                seen.add(s[r])
                r += 1
                length = max(length, r - l)
            else:
                seen.remove(s[l])
                l += 1
        return length