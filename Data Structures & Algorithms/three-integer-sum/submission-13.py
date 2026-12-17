class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]: 
        #[-1,0,1,2,-1,-4]

        #[-4,-1,-1,0,1,2]
        def incr(i):
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i+=1
            return i+1


        def decr(i):
            while i-1 > 0 and nums[i] == nums[i-1]:
                i-=1
            return i-1
        nums.sort()
        res = []
        i=0
        #for i in range(len(nums)):
        while i < len(nums)-1:
            l = i+1
            r = len(nums)-1
            while l<r and r < len(nums): 
                if nums[i] + nums[l] + nums[r] == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    l=incr(l)
                    r=decr(r)
                elif nums[i] + nums[l] + nums[r] > 0:
                    r=decr(r)
                elif nums[i] + nums[l] + nums[r] < 0:
                    l=incr(l)
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i+=1
            i+=1
        return res

            












            
