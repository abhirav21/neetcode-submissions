class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        ROWS = len(matrix)
        COLS = len(matrix[0])
        visited = set()
        cache = {}
        def dfs(r,c, prev):

            if r == ROWS or c == COLS or r <0 or c < 0 or (r,c) in visited  or matrix[r][c] <= prev:
                return 0
            if (r,c,prev) in cache:
                return cache[(r,c,prev)]
            visited.add((r,c))
            maxVal = max(dfs(r+1, c, matrix[r][c]) , dfs(r-1, c, matrix[r][c]) , dfs(r, c+1, matrix[r][c]) , dfs(r, c-1, matrix[r][c]))
            visited.remove((r,c))
            cache[(r,c,prev)] = 1+maxVal
            return cache[(r,c,prev)]
        
        maxVal = -1

        for r in range(ROWS):
            for c in range(COLS):
                maxVal = max(dfs(r,c, -1), maxVal)

        return maxVal

            


