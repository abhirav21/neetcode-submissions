class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        
        l = 0 
        r = 1
        #print('len(nums)',len(nums))
        while r < len(nums) and l < len(nums) and l < r:
            
            windowLen = r-l
            #print("windowLen <=k", windowLen <=k)
            if (windowLen <=k) and nums[l] == nums[r]:
                return True
           
            if windowLen >= k:
                l += 1
                r = l+1
            else:
                r+=1  
            # print("l",l )
            # print("r",r ) 
            # print(r < len(nums) )        


        return False
