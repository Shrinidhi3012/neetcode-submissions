class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        square = defaultdict(set)

        for i in range(9):
            for n in range(9):
                if board[i][n] == '.':
                    continue
                if (board[i][n] in rows[i] 
                or board[i][n] in cols[n]
                or board[i][n] in square[i//3,n//3]):
                    return False
                rows[i].add(board[i][n])
                cols[n].add(board[i][n])
                square[i//3,n//3].add(board[i][n])
        return True