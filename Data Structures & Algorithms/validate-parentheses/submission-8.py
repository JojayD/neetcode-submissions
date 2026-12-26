class Solution:
    def isValid(self, s: str) -> bool:
        key={
            "}":"{",
            "]":"[",
            ")":"("
        }

        stack = []

        for char in s:
            if stack and char in key:
                if stack[-1] == key[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        
        if not stack:
            return True
        else:
            return False
