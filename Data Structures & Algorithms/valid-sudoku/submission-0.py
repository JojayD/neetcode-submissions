class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS, COLS = len(board), len(board[0])
        row_set = set()
        col_set = set()
        three_by_three_set = set()
        #first check the rows
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] in row_set:
                    print("Return 1")
                    return False
                else:
                    if board[r][c] != '.': 
                        row_set.add(board[r][c])
            row_set.clear()
        for r in range(ROWS):
            for c in range(COLS):
                if board[c][r] in col_set:
                    print("Return 2")
                    return False
                else:
                    if board[c][r] != '.': 
                        col_set.add(board[c][r])
            col_set.clear()
                
        for r in range(3):
            for c in range(3):
                rdx = r * 3
                cdx = c * 3
                for i in range(3):
                    for j in range(3):
                        if board[rdx+i][cdx+j] in three_by_three_set:
                            print("Return 3")
                            return False
                        else:
                            if board[rdx+i][cdx+j] != '.': 
                                three_by_three_set.add(board[rdx+i][cdx+j])
                three_by_three_set.clear()
        return True


            

        