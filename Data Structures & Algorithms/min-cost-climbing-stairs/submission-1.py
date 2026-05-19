# Dynamic Programming - Tabulation
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        min_cost = [0,0]
        i = 2
        while i <= len(cost):
            min_cost.append(min(min_cost[i-2]+cost[i-2], min_cost[i-1]+cost[i-1]))
            i+=1
        return min_cost.pop()


        