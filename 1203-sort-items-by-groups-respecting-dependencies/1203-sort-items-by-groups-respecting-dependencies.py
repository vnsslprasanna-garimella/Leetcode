
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sorting function
        def topological_sort(graph, indegree, size):

            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) == size:
                return result

            return []

        # Sort groups
        sorted_groups = topological_sort(
            group_graph, group_indegree, m
        )

        if not sorted_groups:
            return []

        # Sort individual items
        sorted_items = topological_sort(
            item_graph, item_indegree, n
        )

        if not sorted_items:
            return []

        # Organize items by groups
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Combine groups in sorted order
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer
