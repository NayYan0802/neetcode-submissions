class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        amount = self.area(l, r, heights)
        while l < r:
            if (heights[l] > heights[r]):
                r -= 1
            else:
                l += 1
            amount = max(amount, self.area(l, r, heights))
        return amount
                

    def area(self, l: int, r: int, heights: List[int]) -> int:
        return min(heights[l], heights[r]) * (r - l)