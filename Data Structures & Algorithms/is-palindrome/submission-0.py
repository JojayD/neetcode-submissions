class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_str = []
        for i in range(len(s)):
            if s[i].isalnum():
                new_str.append(s[i].lower())
        word = ''.join(new_str)
        print(word)
        return word[::-1] == word