class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #what we need
        
        s=[]
        res=[0]*len(temperatures)
        for idx, el in enumerate(temperatures):
            while s and s[-1][1] < el:
                i,e = s.pop()
                res[i] = idx-i
            s.append([idx,el])
        
        return res