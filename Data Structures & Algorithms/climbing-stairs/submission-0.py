class Solution:
    def climbStairs(self, n: int) -> int:

        tabulation = [1,2]

        for step in range (2,n):
            tabulation.append(tabulation[step-2] + tabulation[step-1])
        
        return tabulation[n-1]



        