class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        minLen = float("inf")
        l = 0
        currSum = 0
        for r in range(len(nums)):
            currSum+= nums[r]
            while currSum >= target:
                minLen = min(r-l+1, minLen)
                currSum -= nums[l]
                l+=1

        if minLen == float("inf"):
            return 0
        else:
            return minLen
        
        
            
        

            
            



            





