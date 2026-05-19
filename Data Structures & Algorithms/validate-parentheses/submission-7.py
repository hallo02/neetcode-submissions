class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        signs={ "(" : ")", "{" : "}", "[" : "]" }
        opensigns = set(signs.keys())
        for c in s:
            if c in opensigns: 
                stack.append(c)
            else:
                if stack == []: return False
                last = stack.pop()
                if c!=signs[last]: return False
        return len(stack) == 0
            

        