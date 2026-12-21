class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n+1)]
        
        for u,v,w in times:
            graph[u].append((v,w))

        dist = [float('inf')] * (n+1)

        dist[k] = 0

        heap = [(0, k)]

        while heap:
            curr_dist, node = heapq.heappop(heap)

            if curr_dist > dist[node]:
                continue

            for neighbor, weight in graph[node]:
                new_dist = curr_dist + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    heapq.heappush(heap, (new_dist, neighbor))

        max_dist = max(dist[1:])

        if max_dist == float('inf'):
            return -1
        else:
            return max_dist


