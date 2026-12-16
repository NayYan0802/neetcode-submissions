class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)
        count_s1 = defaultdict(int)
        count_s2 = defaultdict(int)
        for s in s1:
            count_s1[s] += 1
        l = 0
        while l < n2 and s2[l] not in count_s1.keys():
            l += 1
        
        if l == n2:
            return False

        r = l
        while r < n2:
            letter = s2[r]
            count_s2[letter] += 1
            while count_s2[letter] > count_s1[letter]:
                count_s2[s2[l]] -= 1
                l += 1
            if r - l + 1 == n1:
                return True
            r += 1
        return False