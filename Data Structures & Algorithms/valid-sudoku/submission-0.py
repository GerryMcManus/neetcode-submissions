class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes = [set() for _ in range(9)]
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        for row in range(9):
            for col in range(9):
                var = board[row][col]
                if (var == "."):
                    continue
                if var in rows[row]:
                    return False
                else:
                    rows[row].add(var)
                if var in columns[col]:
                    return False
                else:
                    columns[col].add(var)
                if var in boxes[(row // 3) * 3 + (col//3)]:
                    return False
                else :
                    boxes[(row // 3) * 3 + (col//3)].add(var)
        return True

