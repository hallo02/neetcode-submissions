class Solution:
    def canJump(self, nums: List[int]) -> bool:

        # - - - - - - - 
        last = len(nums) - 1
        i = last - 1
        while i >= 0:
            if nums[i] + i >= last:
                last = i
            i -= 1
        
        return last == 0


        