"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        mapping = dict()
        queue = deque([node])

        while queue:
            curr = queue.popleft()

            if curr not in mapping:
                mapping[curr] = Node(curr.val)

            for neighbor in curr.neighbors:
                if neighbor not in mapping:
                    mapping[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)

                mapping[curr].neighbors.append(mapping[neighbor])

        return mapping[node]
            
        