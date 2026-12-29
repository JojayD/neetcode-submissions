class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS, COLS = len(board),len(board[0])
        row_set = set()
        col_set = set()
        t_set = set()

        for i in range(ROWS):
            for j in range(COLS):
                num = board[i][j]
                if num == '.':
                    continue
                if num not in row_set:
                    row_set.add(num)
                else:
                    return False
            row_set.clear()
        for j in range(COLS):
            for i in range(ROWS):
                num = board[i][j]
                if num == '.':
                    continue
                if num not in row_set:
                    col_set.add(num)
                else:
                    return False
            col_set.clear()
        
        for i in range(3):
            for j in range(3):
                row, col = i * 3, j * 3
                for r in range(3):
                    for c in range(3):
                        num = board[row+r][col+c]
                        if num == '.':
                            continue
                        if num in t_set:
                            return False
                        else:
                            t_set.add(num)
                t_set.clear()
        
        return True


        