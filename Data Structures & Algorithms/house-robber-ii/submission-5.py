class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)== 1:
            return nums[0]
            
        cache = {}
        def dfs(start, i):
            if i >= (start+len(nums))-1:
                return 0
            if (start,i) in cache:
                return cache[(start,i)]
            
            this = nums[i] + dfs(start, i+2)
            that = dfs(start, i+1)

            cache[(start,i)] =  max(this, that)

            return cache[(start,i)]
        

        return max(dfs(0, 0), dfs(1, 1))