class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num = set()
        for int in nums:
            if int in num:
                return True
            else:
                num.add(int)
        return False
