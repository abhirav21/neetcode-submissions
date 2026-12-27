import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        adjList = {c:[] for c in range(1,n+1)}

        for u,v,t in times:
            adjList[u].append([v,t])
        
        print(adjList)
        
        totalTime = 0
        visited = set()
        heap = [[0,k]]
        while heap:
            time, node = heapq.heappop(heap)
            if node in visited:
                continue
            
            totalTime = time
            visited.add(node)
            for nei, t in adjList[node]:
                heapq.heappush(heap, [time+t,  nei])


        
        return totalTime if len(visited) == n else -1

                


            


        


        