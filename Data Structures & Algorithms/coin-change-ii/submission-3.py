class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        

        cache = {}
        def dfs(i, rem):
            if i == len(coins):
                return 0
            if rem < 0:
                return 0
            if rem == 0:
                return 1
            if (i,rem) in cache:
                return cache[(i,rem)]
            

            cache[(i , rem )] =dfs(i, rem - coins[i]) + dfs(i+1, rem)
            return cache[(i, rem)]
        
        return dfs(0, amount)
        

