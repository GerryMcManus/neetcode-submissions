from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        left = 0
        right = 0
        dq = deque()
        maxNum = []
        while right < len(nums):
            while dq and nums[right] > nums[dq[-1]]:
                dq.pop()
            dq.append(right)
            if right - left + 1 == k:
                if dq and dq[0] < left:
                    dq.popleft()
                maxNum.append(nums[dq[0]])
                left += 1
            right += 1
        return maxNum