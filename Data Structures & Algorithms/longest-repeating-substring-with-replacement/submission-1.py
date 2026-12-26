class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        char={}
        l=0
        biggest = 0
        for r in range(len(s)):
            char[s[r]] = char.get(s[r],0) + 1

            while (r-l+1) - max(char.values()) > k:
                char[s[l]] -=1
                l+=1
            biggest = max(r-l+1, biggest)
        
        return biggest