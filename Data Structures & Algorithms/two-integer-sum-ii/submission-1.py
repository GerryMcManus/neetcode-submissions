class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        p1 = 0
        p2 = len(numbers) - 1
        while (p2 > p1):
            tar = target - (numbers[p2] + numbers[p1])
            if (tar < 0):
                p2 -=1
            if (tar > 0):
                p1 += 1
            if (tar == 0):
                break
        return [p1+1, p2+1]
        