class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS,COLS = len(matrix), len(matrix[0])

        top,bot= 0, ROWS-1

        while top <= bot:
            row = (top+bot)//2

            if target >= matrix[row][0]:
                top = row + 1
            elif target <= matrix[row][-1]:
                bot = row - 1
            else:
                break
        
        l,r = 0,COLS-1
        row = (top+bot)//2
        while l<=r:
            mid = (r+l)//2
            if matrix[row][mid] == target:
                return True
            
            if target>=matrix[row][mid]:
                l = mid + 1
            elif target<=matrix[row][mid]:
                r = mid - 1
        return False


