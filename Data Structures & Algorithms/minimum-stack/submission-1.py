class MinStack:

    def __init__(self):
        self.minStack=[]
        self.stack=[]

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minStack:
            self.minStack.append(val)
        else:
            cur_min = min(val,self.minStack[-1])
            self.minStack.append(cur_min)

    def pop(self) -> None:
        self.minStack.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
