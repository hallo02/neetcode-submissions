class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        o = {}
        for i in nums:
            if i not in o:
                o[i]=1
            else:
                o[i]=o[i]+1
        o=sorted(o.items(), key=lambda item: item[1], reverse=True)
        return [x[0] for x in o][:k]


        