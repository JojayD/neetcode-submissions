class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]

        keys = {"]": "[",")":"(","}":"{"}
        for char in s:
            if stack and char in keys:
                if stack[-1] == keys[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        if not stack:
            return True
        else:
            return False
