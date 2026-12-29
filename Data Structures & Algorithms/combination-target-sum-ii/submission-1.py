class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, path = [], []
        candidates.sort()
        s=set()
        print(candidates)
        def backtrack(start,total):
            if total == target and tuple(path) not in s:
                res.append(path.copy())
                s.add(tuple(path))
            if total > target:
                return
            
            for i in range(start,len(candidates)):
                path.append(candidates[i])
                total += candidates[i]
                backtrack(i+1,total)
                total -= candidates[i]
                path.pop()
        
        backtrack(0,0)
        return res