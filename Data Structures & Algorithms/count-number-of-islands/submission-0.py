class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        def explore(x,y,marker):
            print(x,y)
            if x == len(grid[0]) or y == len(grid): return
            if x < 0 or y < 0: return
            if grid[y][x] != "1": return
            grid[y][x] = marker
            explore(x-1, y, marker)
            explore(x+1, y, marker)
            explore(x, y-1, marker)
            explore(x, y+1, marker)

        marker = 2
        
        for y in range(0, len(grid)):
            for x in range(0, len(grid[y])):
                explore(x,y,str(marker)) 
                marker += 1
        
        return len(set([x for row in grid for x in row if x != "0"]))


        
            



    
