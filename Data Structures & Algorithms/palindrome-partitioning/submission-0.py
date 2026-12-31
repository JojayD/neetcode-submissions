class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res=[]

        def backtrack(j,path):
            if j == len(s):
                res.append(path.copy())
                return

            for i in range(j,len(s)):
                w = s[j:i+1]
                if w != w[::-1]:
                    continue
                path.append(w)
                backtrack(i+1,path)
                path.pop()
        
        backtrack(0,[])
        return res
                
                

