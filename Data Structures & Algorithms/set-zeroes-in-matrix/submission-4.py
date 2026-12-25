class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        ROWS, COLS = len(matrix), len(matrix[0])
        zeroRows, zeroCols = set(), set()

        for r in range(ROWS):                     # pass 1: only look
            for c in range(COLS):
                if matrix[r][c] == 0:
                    zeroRows.add(r)
                    zeroCols.add(c)

        for r in range(ROWS):                     # pass 2: only change
            for c in range(COLS):
                if r in zeroRows or c in zeroCols:
                    matrix[r][c] = 0
        
            


            

        
        