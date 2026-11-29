class Solution:
    def maxArea(self, heights: List[int]) -> int:
        p1 = 0
        p2 = len(heights) -1 
        most = 0
        while (p2 > p1):
            l1 = heights[p1]
            l2 = heights[p2]
            wat = min(l1, l2) * (p2 -p1)
            most = max(wat, most)
            if (l1 < l2):
                p1 += 1
            else:
                p2 -= 1
        return most