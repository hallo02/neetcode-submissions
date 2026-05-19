class Solution:
    def isValid(self, s: str) -> bool:
        state = []
        signs={"(":")" ,"{":"}" ,"[":"]"}
        for c in s:
            if c in signs.keys(): 
                state.append(c)
            else:
                if state == []: return False
                last = state.pop()
                if c==signs[last]:
                    continue
                else:
                    return False
        return len(state) == 0
            

        