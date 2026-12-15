class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        if 0 in nums:
            for i in range(len(nums)):
                if nums[i] == 0:
                    product = 1
                    for j in range(len(nums)):
                        if i!= j:
                            product = product * nums[j]
                    res.append(product)
                else:
                    res.append(0)
        else:
            all = 1
            for i in range(len(nums)):
                all = all * nums[i]
            for i in range(len(nums)):
                res.append(all // nums[i])
        return res