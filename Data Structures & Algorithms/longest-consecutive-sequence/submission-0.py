class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        mlcs=0
        lcs=0
        lastSeen=None

        for i in nums:
            if lastSeen == None:
                lastSeen=i
                lcs=lcs+1
            elif i==lastSeen:
                continue
            elif i == lastSeen+1:
                lastSeen=i
                lcs=lcs+1
            else:
                lastSeen=i
                mlcs = lcs if lcs > mlcs else mlcs
                lcs=1
        return max(lcs,mlcs)


        