class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # [0,1] [1,2] [0,2]
        # 0 = [1,2]
        # 1 = [2]
        preReq = {}
        for crs, pre in prerequisites:
            if crs in preReq:
                preReq[crs].append(pre)
            else:
                preReq[crs] = [pre]
                
        visited = set()
        def dfs(crs):
            if crs not in preReq or (crs in preReq and preReq[crs] == []):
                return True
            if crs in visited:
                return False
            visited.add(crs)

            for pre in preReq[crs]:
                if not dfs(pre):
                    return False

            preReq[crs] = []
            visited.remove(crs)
            return True
        
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True


            

            


            

        

       

        

        

        



        