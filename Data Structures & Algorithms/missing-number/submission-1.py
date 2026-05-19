class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        r = len(nums)
        for idx, i in enumerate(nums):
            r ^= i ^ idx
        return r
        
