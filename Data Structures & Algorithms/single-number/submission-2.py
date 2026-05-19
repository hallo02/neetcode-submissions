class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        # Using bit shifting
        # time O(n)
        # space O(1)
        r = 0
        for x in nums:
            r ^= x
        return r

      
        # Using a set
        # time O(n)
        # space O(n)
        # s = set()
        # for x in nums:
        #     if x in s: s.remove(x)
        #     else: s.add(x) 
        # return s.pop()



        