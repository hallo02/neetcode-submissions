class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for line in board:
            line = [x for x in line if x != "."]
            if len(set(line)) != len(line):
                return False
        
        for column in [list(zeile) for zeile in zip(*board)]:
            print(column)
            column = [x for x in column if x != "."]
            if len(set(column)) != len(column):
                return False

        werte = [0, 3, 6]
        for x,y in [(x, y) for x in werte for y in werte]:
            s=[]
            s.append(board[x][y])
            s.append(board[x][y+1])
            s.append(board[x][y+2])
            s.append(board[x+1][y])
            s.append(board[x+1][y+1])
            s.append(board[x+1][y+2])
            s.append(board[x+2][y])
            s.append(board[x+2][y+1])
            s.append(board[x+2][y+2])
            s=[x for x in s if x != "."]
            if(len(s)) != len(set(s)):
                return False

        return True
    