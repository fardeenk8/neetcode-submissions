class Solution:

    def bfs(self, graph, start, visited):
            queue = deque()

            visited.add(start)
            queue.append(start)

            while queue:
                vertex = queue.popleft()

                for neighbor in graph[vertex]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)


    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set()
        components = 0

        for vertex in range(n):
            if vertex not in visited:
                components += 1
                self.bfs(graph, vertex, visited)
        return components


