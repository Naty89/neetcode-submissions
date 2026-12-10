class Solution:
    def maxArea(self, heights: List[int]) -> int:
    
        A = 0
        BestA = 0
        left = 0
        right = len(heights) - 1
        while left < right:
            A = min(heights[left], heights[right]) * (right - left)
            BestA = max(BestA, A)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return BestA