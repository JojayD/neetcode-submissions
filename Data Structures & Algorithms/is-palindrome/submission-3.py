class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = "".join(c.lower() for c in s if c.isalpha())
        print(clean)

        l,r = 0,len(clean)-1

        while l < r:
            print(clean)
            if clean[l] != clean[r]:
                return False
            l+=1
            r-=1
        
        return True
        