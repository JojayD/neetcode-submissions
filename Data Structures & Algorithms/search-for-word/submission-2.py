class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS,COLS = len(board), len(board[0])
        v=set()
        #we are going to backtrack
        def backtrack(i,j,idx):
            if idx == len(word):
                return True
            if not (0<=i<ROWS) or not (0<=j<COLS) or (i,j) in v:
                return False
            
            if not word[idx]==board[i][j]:
                return False
            
            
            v.add((i,j))
            res=(backtrack(i+1,j,idx+1) 
            or backtrack(i-1,j,idx+1) 
            or backtrack(i,j+1,idx+1) 
            or backtrack(i,j-1,idx+1) )
            v.remove((i,j))

            return res
        
        idx = 0

        for r in range(ROWS):
            for c in range(COLS):
                if backtrack(r,c,0):
                    return True
        
        return False

            
            