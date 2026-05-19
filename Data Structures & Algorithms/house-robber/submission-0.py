class Solution:
    def rob(self, nums: List[int]) -> int:

        # -- -- -- -- -- --

        money = [nums[0]]    
        
        i=1
        while i < len(nums):
            if i == 1:
                money.append(max(money[i-1], nums[i]))
            else:
                money.append(max(money[i-1], money[i-2] + nums[i]))
            i = i + 1

        return money[len(money)-1]
        
        

            
        