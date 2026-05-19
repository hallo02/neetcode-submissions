class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        buy = prices[0]
        profit = 0
        
        for idx, p in enumerate(prices):
            if idx == 0: continue
            buy = prices[idx-1] if prices[idx-1] < buy else buy
            profit = p - buy if p - buy > profit else profit
            
        return profit
            
    