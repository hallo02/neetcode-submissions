class Solution:
    def isValid(self, s: str) -> bool:
        state = []
        openc = {'(', '{', '['}
        for c in s:
            if state == []:
                if c not in openc:
                    return False
                state.append(c)
                continue
            if c in openc: 
                state.append(c)
            else:
                last = state.pop()
                if last=='(' and c==")" or last == '{' and c=='}' or last == '[' and c==']':
                    continue
                else:
                    return False
        return len(state) == 0
            

        