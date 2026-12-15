class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        res = list()
        for i in range(k):
            res.append(count.most_common()[i][0])
        return res