class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set(nums)
        result = 0
        for start in hs:
            if start-1 not in hs:
                length = 1
                while start+length in hs:
                    length +=1
                result = max(result,length)
        return result