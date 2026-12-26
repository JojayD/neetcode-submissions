class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS,COLS = len(matrix)-1, len(matrix[0])-1

        #first loop top and bot

        top, bot = 0, ROWS

        while top <= bot:
            mid = (top+bot)//2

            if matrix[mid][0] <= target < matrix[mid][-1]:
                break

            if matrix[mid][0] <= target: 
                top = mid + 1
            elif matrix[mid][-1] >= target:
                bot = mid - 1
            

        l,r = 0, COLS 
        row = (top + bot) // 2 
        while l <= r:
            mid = (r+l)//2
            
            if matrix[row][mid] == target:
                return True
            if matrix[row][mid] <= target:
                l = mid + 1
            elif matrix[row][mid] >= target:
                r = mid - 1
            
        return False  