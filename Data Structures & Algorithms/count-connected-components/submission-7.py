class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adjList = {e :[] for e in range(n)}

        for u,v in edges:
            adjList[u].append(v)
            adjList[v].append(u)

        visited = set()

        def dfs(u):
            if u in visited:
                return
            
            visited.add(u)

            for nei in adjList[u]:
                dfs(nei)
            
            return
        
        count= 0
        for i in range(n):
            if i not in visited:
                count+=1
                dfs(i)
        return count


        

        




        



        
        

        