from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # Assign unique groups to items without one
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        item_deg = [0] * n
        group_graph = [[] for _ in range(m)]
        group_deg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_graph[b].append(i)
                item_deg[i] += 1
                if group[b] != group[i]:
                    group_graph[group[b]].append(group[i])
                    group_deg[group[i]] += 1

        def topo(graph, deg, count):
            q = deque(i for i in range(count) if deg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return order if len(order) == count else []

        item_order = topo(item_graph, item_deg, n)
        group_order = topo(group_graph, group_deg, m)
        if not item_order or not group_order:
            return []

        buckets = defaultdict(list)
        for i in item_order:
            buckets[group[i]].append(i)

        ans = []
        for g in group_order:
            ans.extend(buckets[g])
        return ans
