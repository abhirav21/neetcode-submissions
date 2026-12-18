class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:


        ROWS = len(grid)
        COLS = len(grid[0])


        q = deque()
        first = []
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    first.append([r,c])
        q.append(first.copy()) 
        def addRotten(r,c, curr):
            if r < 0 or c < 0 or r == ROWS or c == COLS or grid[r][c]!=1:
                return
            grid[r][c] = 2
            curr.append([r,c])
            
        minutes = 0
        #print("q",q)
        while q:
            level = q.popleft()
            print("level", level)
            curr= []
            minutes+=1
            # if minutes > 5:
            #     break
            for r,c in level:
                #print("r,c",r,c)
                addRotten(r+1,c, curr)
                addRotten(r-1,c, curr)
                addRotten(r,c+1, curr)
                addRotten(r,c-1, curr)
            print("curr",curr)
            if curr:
                q.append(curr.copy())
                print("current q",q)
        print("final q",q)
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        return minutes -1
        
        

            

       
        
                











        