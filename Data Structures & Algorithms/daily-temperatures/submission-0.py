class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = []
        for i , n in enumerate(temperatures):
            while stack and n > stack[-1][0]:
                tstack, istack = stack.pop()
                res[istack] = i - istack
            stack.append((n,i))
        return res