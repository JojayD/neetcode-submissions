class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack=[]

        sorted_pos = [(pos, speed) for pos, speed in zip(position, speed)]
        sorted_pos.sort(key=lambda x: x[0], reverse=True)
        for p,s in sorted_pos:
            time=(target-p)/s
            stack.append(time)
            if stack and len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)