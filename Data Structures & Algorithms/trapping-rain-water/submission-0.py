class Solution:
    def trap(self, height: List[int]) -> int:
        
        
        l, r = 0, len(height) - 1
        res = 0
        lHeight, rHeight = 0, 0

        while l < r:
            if height[l] < height[r]:        
                if height[l] > lHeight:
                    lHeight = height[l]      
                else:
                    res += lHeight - height[l]
                l += 1
            else:                            
                if height[r] > rHeight:
                    rHeight = height[r]
                else:
                    res += rHeight - height[r]
                r -= 1

        return res