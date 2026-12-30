class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res,path=[],[]

        def backtrack(o,c):
            if len(path) == 2*n:
                s = ''.join(path)
                res.append(s)
            
            if c > o :
                return
        
            if o < n:
                path.append("(")
                backtrack(o+1,c)
                path.pop()
            
            if c < n:
                path.append(")")
                backtrack(o,c+1)
                path.pop()

        backtrack(0,0)
        return res