from collections import deque, defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        adj = defaultdict(list)
        ind = defaultdict(int)
        q = deque()
        visited = set()

        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
            ind[a] += 1
            ind[b] += 1

        q.append(0)
        visited.add(0)

        while q:
            for _ in range(len(q)):
                node = q.popleft()
                
                for dep in adj[node]:
                    if dep not in visited:
                        q.append(dep)
                        visited.add(dep)

        return len(visited) == n

        
