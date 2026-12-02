class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px, py = find(x), find(y)
            if px == py:
                return
            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1

        # Build the groups
        for a, b in pairs:
            union(a, b)

        # Group characters by their representative
        groups = {}
        for i in range(n):
            root = find(i)
            groups.setdefault(root, []).append(s[i])

        # Sort characters in each group
        for root in groups:
            groups[root].sort()

        # Rebuild the string using a pointer for each group
        ptr = {root: 0 for root in groups}
        res = []
        for i in range(n):
            root = find(i)
            res.append(groups[root][ptr[root]])
            ptr[root] += 1
        
        return "".join(res)
