class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=[x.lower() for x in s if x.isalnum()]
        x=0
        y=len(s)-1
        while x < y:
            if s[x] != s[y]: return False
            x=x+1
            y=y-1
        return True


        