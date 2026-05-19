class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        r = 0
        i = 1
        while i <= len(nums):
            r ^= i
            i += 1

        for i in nums:
            r ^= i
        
        return r
        
