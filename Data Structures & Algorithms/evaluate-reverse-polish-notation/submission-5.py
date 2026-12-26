class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s=[]
        for char in tokens:
            if char == "+":
                s.append(s.pop()+s.pop())
            elif char == "-":
                a,b = s.pop(),s.pop()
                s.append(int(b-a))
            elif char == "/":
                a,b = s.pop(), s.pop()
                s.append(int(b/a))
            elif char == "*":
                s.append(s.pop() * s.pop())
            else:
                s.append(int(char))
        return s[0]
