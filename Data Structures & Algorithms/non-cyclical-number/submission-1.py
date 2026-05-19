class Solution:
    def isHappy(self, n: int) -> bool:
    
        def alg(n: int) -> int:
            r = 0
            while n > 0:
                digit = n % 10
                r += (digit * digit)
                n //= 10
            return r

        s = set()
        one = alg(n)

        while one not in s and one != 1:
            s.add(one)
            one = alg(one)
                
        return one == 1 # 1 -> non-cyclical number -> true