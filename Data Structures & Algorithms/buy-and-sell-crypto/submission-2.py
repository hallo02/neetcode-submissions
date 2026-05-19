class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        buy = (0, prices[0])
        profit = 0
        
        for idx, p in enumerate(prices):
            if idx == 0: continue

            buy = (idx-1,prices[idx-1]) if prices[idx-1] < buy[1] else buy
            profit = p - buy[1] if p - buy[1] > profit else profit
            
        return profit
            
    