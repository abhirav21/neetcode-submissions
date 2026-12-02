class Solution:
    def numDecodings(self, s: str) -> int:
        cache = {}

        def isLetter(piece):
            return piece[0] != "0" and 1 <= int(piece) <= 26



        def dfs(i, j):                                  # piece = s[i..j]
            # BASE CASE
            if j >= len(s):
                return 1 if i == j else 0               # count this split


            if (i, j) in cache:
                return cache[(i, j)]
            count = 0

            # CUT: only if the piece is valid
            if isLetter(s[i:j+1]):
                count += dfs(j + 1, j + 1)


            # DON'T CUT: grow the piece
            if j - i + 1 < 2:                           # only up to 2 digits
                count += dfs(i, j + 1)

            cache[(i, j)] = count
            return count

        return dfs(0, 0)