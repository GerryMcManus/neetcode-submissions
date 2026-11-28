class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        arr = []
        currentSum = 1
        for num in nums:
            arr.append(currentSum)
            currentSum *= num
        currentSum = 1
        for a, num in enumerate(reversed(nums)):
            arr[len(arr)-a-1] *= currentSum
            currentSum *= num
        return arr
        