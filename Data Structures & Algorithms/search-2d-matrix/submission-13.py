class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS,COLS=len(matrix)-1, len(matrix[0])-1
        
        top,bot = 0, ROWS
        while top<=bot:
            row = (top+bot)//2

            if target > matrix[row][-1]:
                top=row+1
            elif target < matrix[row][0]:
                bot=row-1
            else:
                break
        
        l,r = 0, COLS

        while l<=r:
            mid = (r+l)//2

            if matrix[row][mid]==target:
                return True
            if target < matrix[row][mid]:
                r=mid-1
            else:
                l=mid+1
        return False
        