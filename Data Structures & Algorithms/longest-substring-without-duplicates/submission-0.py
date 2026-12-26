class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        longest = 0
        v= set()
        for r in range(len(s)):
            while s[r] in v:
                v.remove(s[l])
                l+=1
            v.add(s[r])
            longest=max(longest,len(v))

                
        return longest