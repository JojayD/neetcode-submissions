class Solution:
    def isValid(self, s: str) -> bool:
        #goal to figure whether a string is valid or not
        # how do we know if 
        # how can we solve it we can use a stack to push and pop the specific characters, 
        stack=[]

        keys = {
            "]":"[",
            "}":"{",
            ")":"("
        }

        for el in s:
            if len(stack) > 0 and stack[-1] not in keys:
                stack.append(el)
            else:
                if el in stack and stack[-1] == keys[el]:
                    stack.pop()
                else:
                    return False
        if len(s) >=1:
            return False
        else:
            return True