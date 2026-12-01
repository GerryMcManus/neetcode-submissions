class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxPiles = max(piles)
        minNum = 1
        while minNum < maxPiles:
            p0 = (maxPiles + minNum) // 2
            count = 0
            for n in piles:
                count += (n + p0 - 1) // p0 
            if count > h:
                minNum = p0 + 1
            else:
                maxPiles = p0
        return minNum
