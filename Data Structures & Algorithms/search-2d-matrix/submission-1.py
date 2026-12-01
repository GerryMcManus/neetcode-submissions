class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        upperIndex = cols * rows - 1
        lowerIndex = 0
        while lowerIndex <= upperIndex:
            p0 = (upperIndex + lowerIndex) // 2
            print(p0)
            check = matrix[p0 // cols][p0 % cols]
            if check == target:
                return True
            if check < target:
                lowerIndex = p0 + 1
            else:
                upperIndex = p0-1
        return False