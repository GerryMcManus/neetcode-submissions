class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        largestSum = 0
        for t, n in enumerate(heights):
            while stack and n < heights[stack[-1]]:
                height = heights[stack.pop()]
                left = stack[-1] if stack else -1
                width = t - left - 1
                largestSum = max(height * (width), largestSum)
            stack.append(t)
        while stack:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            width = len(heights) - left - 1
            largestSum = max(height * (width), largestSum)
        return largestSum