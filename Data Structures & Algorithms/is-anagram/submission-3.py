class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        a = [0]*26
        b = [0]*26
        
        for char in s:
            cur_char = ord(char)-ord('a')
            a[cur_char] += 1
        
        for char2 in t:
            cur_char2 = ord(char2)-ord('a')
            b[cur_char2] += 1
        return a==b