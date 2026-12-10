class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        cache = {}

        def dfs(i, j):
            # Base case: pattern is finished
            if j == len(p):
                return i == len(s)

            if (i, j) in cache:
                return cache[(i, j)]

            # Does the current letter fit the current pattern character?
            match = i < len(s) and (s[i] == p[j] or p[j] == ".")

            # Case 1: the pattern character is followed by "*"
            if j + 1 < len(p) and p[j + 1] == "*":
                cache[(i, j)] = (dfs(i, j + 2) or              # use zero
                                 (match and dfs(i + 1, j)))    # use one more
                return cache[(i, j)]

            # Case 2: a normal character or "."
            cache[(i, j)] = match and dfs(i + 1, j + 1)
            return cache[(i, j)]

        return dfs(0, 0)