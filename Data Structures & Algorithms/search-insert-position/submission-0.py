class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:


        l = 0 
        r = len(nums) -1 


        while l<=r:
            print("l",l)
            print("r",r)
            m = (l+r)//2

            if nums[m] == target:
                return m
            elif nums[m] > target:
                r -=1
            else:
                l+=1
            

        print("m",m)
        return m+1 if target > nums[m] else m

        