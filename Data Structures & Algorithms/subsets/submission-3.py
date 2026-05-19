class Solution:
    def __init__(self):
        self.sets = set()   

    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.removeOne(nums)
        self.sets.add(())
        return [list(x) for x in list(self.sets)]

    def removeOne(self, nums: List[int]):
        if len(nums) == 0: return
        if tuple(nums) in self.sets: return
        self.sets.add(tuple(nums))
        for idx,v in enumerate(nums):
            self.removeOne(nums[:idx]+nums[idx+1:])

    