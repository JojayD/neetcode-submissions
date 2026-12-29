class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []
        res = 0
        for t in tokens:

            if t == "+":
                while s:
                    res += s.pop()
            elif  t == "-":
                while s:
                    res -= s.pop()
            elif t == "*":
                while s:
                    res *= s.pop()
            elif t == "/":
                while s:
                    res *= s.pop()
            else:
                s.append(int(t))
         
        return res

