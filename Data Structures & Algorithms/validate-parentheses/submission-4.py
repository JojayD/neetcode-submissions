class Solution:
    def isValid(self, s: str) -> bool:
        s=[]

        keys = {"]": "[",")":"(","}":"{"}

        for char in s:
            print("string")
            if s and char in keys:
                if stack[-1] == keys[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        if not s:
            return True
        else:
            return False
