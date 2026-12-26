class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Question can the string contain any numbers that are 
        #Ok so we now now its englsih characters

        """
        The problem, trying to figure out if a string is an anagram
        By definition two string is an anagram if they have the same amount of characters with with the exact same amount for each individual charater
        The appraoch: more brute force we store each characters ord number in an array for each individual character then compare them, 
        """

        s1,s2 = 26*[0], 26*[0]
        
        for char in s:
            s1[ord(char) - ord('a')] += 1
        for char in t:
            s2[ord(char) - ord('a')] += 1


        return s1 == s2
        
        