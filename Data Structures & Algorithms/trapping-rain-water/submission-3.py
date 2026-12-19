class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        

        # l = 0 
        # r = len(height)-1

        # maxLeft = height[l]
        # maxRight = height[r]
        # res= 0
        # while l<r:
        #     if maxLeft < maxRight:
        #         l+=1
        #         maxLeft = max(maxLeft, height[l])
        #         res+= maxLeft - height[l]
        #     else:
        #         r-=1
        #         maxRight = max(maxRight, height[r])
        #         res+= maxRight - height[r]
        # return res
        
        maxLeft = [0 for i in height]
        maxRight = [0 for i in height]

        maxLeft[0] = height[0]
        for idx, i in enumerate(height):
            if idx!=0:
                maxLeft[idx] = max(maxLeft[idx-1], height[idx])

        
        maxRight[len(height)-1] = height[len(height)-1]
        for idx in range(len(height)-2, -1,-1):
            maxRight[idx] = max(maxRight[idx+1], height[idx])

        res = 0
        for idx, i in enumerate(height):
            res+=min(maxLeft[idx], maxRight[idx])-height[idx]
        
        return res

        

        

        



            

