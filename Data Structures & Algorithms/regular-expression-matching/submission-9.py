class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        cache = {}

        def dfs(i, j):
            if j == len(p):
                return i == len(s)
            if (i, j) in cache:
                return cache[(i, j)]

            if j + 1 < len(p) and p[j + 1] == "*":
                if dfs(i, j + 2):                                   # use zero
                    cache[(i, j)] = True
                elif i < len(s) and (p[j] == "." or p[j] == s[i]):
                    cache[(i, j)] = dfs(i + 1, j)                   # use one more
                else:
                    cache[(i, j)] = False
            elif i == len(s):
                cache[(i, j)] = False
            elif p[j] == "." or s[i] == p[j]:
                cache[(i, j)] = dfs(i + 1, j + 1)
            else:
                cache[(i, j)] = False

            return cache[(i, j)]

        return dfs(0, 0)