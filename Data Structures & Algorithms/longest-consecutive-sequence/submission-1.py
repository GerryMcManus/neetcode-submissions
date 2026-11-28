class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)
        longestLength = 0
        for num in nums:
            if (num - 1) not in hashSet:
                currentLength = 1
                longestLength = max(longestLength, currentLength)
                while num + 1 in hashSet:
                    currentLength += 1
                    num += 1
                    longestLength = max(longestLength, currentLength)
        return longestLength

        