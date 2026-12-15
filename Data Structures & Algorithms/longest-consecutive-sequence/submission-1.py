class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set(nums)
        if len(nums)>0:
            result = 1
        else:
            return 0
        for i in range(len(nums)):
            start = nums[i]
            if not (start - 1) in hs and (start + 1) in hs:
                result_temp = 2
                val = start + 2 
                while (val in hs):
                    val += 1
                    result_temp += 1
                if result_temp > result:
                    result = result_temp
        return result