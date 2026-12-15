class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict
        rows = defaultdict(list)
        columns = defaultdict(list)
        squares = defaultdict(list)

        for r in range(len(board)): 
            for c in range(len(board)):
                if board[r][c] != '.':
                    if board[r][c] in rows[r]: 
                        return False
                    if board[r][c] in columns[c]:
                        return False
                    if board[r][c] in squares[(r //3 , c //3)]:
                        return False
                    rows[r].append(board[r][c])
                    columns[c].append(board[r][c])
                    squares[((r //3 , c //3))].append(board[r][c])
                
        return True
