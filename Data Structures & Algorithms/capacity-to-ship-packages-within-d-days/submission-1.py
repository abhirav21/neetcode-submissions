class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        l=max(weights)
        r = sum(weights)

        def getDaysBasedOnWeight(maxWeight):
               
            curr = 0 
            days = 1
            for weight in weights:
                if weight > maxWeight:
                    print(f" weight capacity too small for a day")      
                    days=float("inf")
                    break
                if curr+weight <= maxWeight:
                    curr+= weight
                else:
                    days+=1
                    curr = weight
            return days
            print("days==>",days)
        #getDays(10)
        output = []
        while l<=r:
            print("l", l)
            print("r", r)
            m = (l+r)//2
            res = getDaysBasedOnWeight(m) 
            print("Trying for weight capacity", m , "days", res)
            if res == days:
                print("try reducing weight camcapcity again")
                r = m-1
                output.append(m)
                #return m
            if res > days:
                print("increasing weight capacity")
                l= m+1
            elif res < days:
                output.append(m)
                print("reducing weight capacity")
                r = m-1
        return min(output)
            
        
        


        
                
            
