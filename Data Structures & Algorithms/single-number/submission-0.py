class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        # 3 2 3

        s = set()
        for x in nums:
            if x in s: s.discard(x)
            else: s.add(x) 
        return s.pop()



        