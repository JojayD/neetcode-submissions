class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #what we can do is count the characters through the ord characters
        char_ord1 = [0] * 26
        char_ord2 = [0] * 26

        for i in range(len(s)):
            char_ord1[ord(s[i]) - ord('a')] += 1
        for i in range(len(s)):
            char_ord2[ord(t[i]) - ord('a')] += 1
        
             

        return char_ord1 == char_ord2

