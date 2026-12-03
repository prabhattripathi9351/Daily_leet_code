from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_adj = [[] for i in range(m)]
        adj_item = [[] for i in range(n)]
        item_indegree = [0]*n
        group_indegree = [0]*m

        for i in range(n):
            for j in beforeItems[i]:

                adj_item[j].append(i)
                item_indegree[i] += 1

                if group[i] != group[j]:

                    group_adj[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        def topoSort(adj, indegree):

            queue = deque([
                i for i in range(len(indegree))
                if indegree[i] == 0
            ])

            order = []

            while queue:

                node = queue.popleft()
                order.append(node)

                for neigh in adj[node]:

                    indegree[neigh] -= 1

                    if indegree[neigh] == 0:
                        queue.append(neigh)

            return order if len(order) == len(indegree) else []

        group_order = topoSort(group_adj, group_indegree)
        item_order = topoSort(adj_item, item_indegree)
        if len(group_order) != m or len(item_order) != n:
            return []
        grouped_items = [[] for i in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)
        ans = []
        for g in group_order:
            ans.extend(grouped_items[g])
        return ans