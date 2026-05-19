class Solution:
    def isValid(self, s: str) -> bool:
        state = []
        openc = {'(', '{', '['}
        for c in s:
            if c in openc: 
                state.append(c)
            else:
                if state == []: return False
                
                last = state.pop()
                if last=='(' and c==")" or last == '{' and c=='}' or last == '[' and c==']':
                    continue
                else:
                    return False
        return len(state) == 0
            

        