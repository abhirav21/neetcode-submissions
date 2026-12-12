class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1Len = len(s1)
        l = 0        
        countMap1 = {}
        for s in s1:
           countMap1[s] = countMap1.get(s, 0) + 1
        countMap2 ={}

        def compareMaps(map1, map2):
            for m in map1:
                if map1[m]!=map2.get(m, -1):
                    return False
            return True

        for r in range(len(s2)):
            countMap2[s2[r]] = countMap2.get(s2[r], 0) + 1
           
            while r-l+1 > s1Len:
                countMap2[s2[l]]-=1
                l+=1
            if compareMaps(countMap1, countMap2):
                return True
        return False
            
            

      


        







        