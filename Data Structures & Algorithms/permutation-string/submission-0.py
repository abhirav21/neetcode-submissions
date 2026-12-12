class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1Len = len(s1)
        l = 0        
        countMap1 = {}
        for s in s1:
            if s in countMap1:
                countMap1[s]+=1
            else:
                countMap1[s]=0  
        countMap2 ={}

        def compareMaps(map1, map2):
            for m in map1:
                if m in map1 and m in map2:
                    if map1[m]!=map2[m]:
                        return False
                else:
                    return False
            return True

        for r in range(len(s2)):

            if s2[r] in countMap2:
                countMap2[s2[r]]+=1
            else:
                countMap2[s2[r]]=0  
            
            while r-l+1 > s1Len:
                countMap2[s2[l]]-=1
                l+=1
            if compareMaps(countMap1, countMap2):
                return True
        return False
            
            

      


        







        