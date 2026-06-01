class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        cout = {'}':'{',']':'[',')':'('}
        for c in s:
            if c in cout:
                if stack and stack[-1]==cout[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False
