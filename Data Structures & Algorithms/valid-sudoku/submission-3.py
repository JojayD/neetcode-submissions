class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS,COLS = len(board), len(board[0])
        row_set = set()
        col_set = set()
        box_set = set()

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == '.':
                    continue
                if board[r][c] not in row_set:
                    row_set.add(board[r][c])
                else:
                    return False
            row_set.clear()
        
        for c in range(COLS):
            for r in range(ROWS):
                if board[r][c] == '.':
                    continue
                if board[r][c] not in col_set:
                    col_set.add(board[r][c])
                else:
                    return False
            col_set.clear()
        
        for i in range(3):
            for j in range(3):
                row_start = i* 3
                col_start= j* 3
                for r in range(3):
                    for c in range(3):
                        if board[r+row_start][c+col_start] == '.':
                            continue
                        if board[r+row_start][c+col_start] not in box_set:
                            box_set.add(board[r+row_start][c+col_start])
                        else:
                            return False
                box_set.clear()
        return True

