from heapq import heappop,heappush
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adjlist=[]

        for i in range(n):
            adjlist.append([])

        for t in times:
            x=t[0]-1
            y=t[1]-1
            w=t[2]

            adjlist[x].append([y,w])
            

        heap=[]
        dist=[float("inf")]*n

        k-=1
        dist[k]=0

        heappush(heap, (0, k))

        while len(heap)>0:
            d,u=heappop(heap)
            for v,w in adjlist[u]:
                if dist[u]+w<dist[v]:
                    dist[v]=dist[u]+w
                    heappush(heap,(dist[v],v))

        ans=max(dist)

        if ans==float("inf"):
            return -1
        return ans


        