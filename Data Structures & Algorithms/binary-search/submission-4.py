class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lowerbound = 0
        upperbound = len(nums) - 1
        while lowerbound <= upperbound:
            p0 = (lowerbound + upperbound) // 2

            if nums[p0] == target:
                return p0
            if nums[p0] < target:
                lowerbound = p0 + 1
            else:
                upperbound = p0 - 1 
        return -1

        