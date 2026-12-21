class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #Valid tree if there are no cycles and the tree is fully connected. From the problem's information, we immediately know a valid tree will always have 1 less edge than number of nodes (n - 1). There can also be no duplicates. Create a set and store each pair of nodes within the set, check if visited node is in set. If so, return false due to a cycle detected. Else, use dfs on neighbors. Visit all nodes and return true or return false if all nodes are not present.
        #Base case for recursive DFS
        if len(edges) != n - 1:
            return False
        
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visit = set()
        def dfs(node, par):
            if node in visit:
                return False

            visit.add(node)
            for nei in adj[node]:
                if nei == par:
                    continue
                if not dfs(nei, node):
                    return False
            return True

        return dfs(0, -1) and len(visit) == n
        
        
        
        