class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen = dict()
        for letter in s:
            seen[letter] = seen.get(letter, 0) + 1
        for letter in t:
            seen[letter] = seen.get(letter, 0) - 1
            if seen[letter] < 0:
                return False
        return True