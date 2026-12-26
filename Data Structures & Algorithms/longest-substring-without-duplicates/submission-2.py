class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #Use a sliding window
        v = set()
        l = 0
        res = 0
        for r in range(len(s)):
            while s[r] in v:
                v.remove(s[l])
                l+=1 
            v.add(s[r])
            cur = (r-l)+1
            res = max(res,cur) 
        return res