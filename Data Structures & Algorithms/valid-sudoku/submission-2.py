from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            rhs = set()
            for i in row:
                if i in rhs:
                    return False
                elif i == ".":
                    continue
                else:
                    rhs.add(i)

        for col in range(9):
            chs = set()
            for index in range(9):
                if board[index][col] in chs:
                    return False
                elif board[index][col] == ".":
                    continue
                else:
                    chs.add(board[index][col])

        hm = defaultdict(set)
        for r in range(9):
            for c in range(9):
                key = (r // 3, c // 3)
                if board[r][c] in hm[key]:
                    return False
                elif board[r][c] == ".":
                    continue
                else:
                    hm[key].add(board[r][c])
        return True
