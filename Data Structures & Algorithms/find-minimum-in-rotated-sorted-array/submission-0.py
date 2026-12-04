class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) -1
        while r > l:
            n = (r + l) // 2
            if (nums[n] > nums[r]):
                l = n + 1
            else:
                r = n
        return nums[r]

        