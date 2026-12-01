class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        lmax, rmax = 0, 0
        moved = True
        squares = 0
        while (right > left):
            if (moved):
                squares += max(rmax - height[right], 0)
            else:
                squares += max(lmax - height[left], 0)
            rmax = max(height[right], rmax)
            lmax = max(height[left], lmax)
            if (height[left] < height[right]):
                left += 1
                moved = False
            else:
                right -= 1
                moved = True
        return squares
            
        
        