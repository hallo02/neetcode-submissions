class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        o={}
        for l in strs:
            sort = tuple(sorted(l))
            if sort in o:
                o[sort].append(l)
            else:
                o[sort]=[l]
        return list(o.values())
            
            
        