class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1 
        area = 0
        res = 0
        while l < r:
            width = r - l

            if heights[l] < heights[r]:
                area = heights[l] * width     
                l += 1                        
            else:
                area = heights[r] * width      
                r -= 1

            if area > res:
                res = area
        
        return res