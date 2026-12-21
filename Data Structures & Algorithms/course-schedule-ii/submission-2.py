class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preReq = {c :[] for c in range(numCourses)}

        for crs, pre in prerequisites:
            preReq[crs].append(pre)

        res = []
        visited = set()
        visiting = set()
        def dfs(crs):
            if crs in visited:
                return True
            if crs in visiting:
                return False

            visiting.add(crs)
            
            
            for pre in preReq[crs]:
                if not dfs(pre):
                    return False
            visited.add(crs)
            visiting.remove(crs)
            res.append(crs)
            return True

        
        for crs in range(numCourses):
            if not dfs(crs):
               return []
            
        return res
            


       

            

            

        