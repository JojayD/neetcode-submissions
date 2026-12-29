class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS=len(matrix)-1
        COLS = len(matrix[0])-1

        top, bot= 0,ROWS

        while top<=bot:
            mid=(top+bot)//2

            if target > matrix[mid][0]:
                top=mid+1
            elif target < matrix[mid][-1]:
                bot=mid-1
            else:
                break
        l,r = 0, COLS
        row=(top+bot)//2
        while l<=r:
            mid=(l+r)//2
            if target == matrix[row][mid]:
                return True
            
            if target > matrix[row][mid]:
                l = mid + 1
            elif target < matrix[row][mid]:
                r =mid-1
        
        return False
