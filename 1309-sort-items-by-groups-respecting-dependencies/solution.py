from collections import defaultdict, deque
from typing import List


class Solution:

  def sortItems(
      self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
  ) -> List[int]:
    for i in range(n):
      if group[i] == -1:
        group[i] = m
        m += 1

    item_graph = [[] for _ in range(n)]
    item_indegree = [0] * n
    group_graph = [[] for _ in range(m)]
    group_indegree = [0] * m

    for curr in range(n):
      for prev in beforeItems[curr]:
        item_graph[prev].append(curr)
        item_indegree[curr] += 1
        if group[prev] != group[curr]:
          group_graph[group[prev]].append(group[curr])
          group_indegree[group[curr]] += 1

    def topo_sort(graph: List[List[int]], indegree: List[int]) -> List[int]:
      q = deque(i for i, deg in enumerate(indegree) if deg == 0)
      order = []
      while q:
        node = q.popleft()
        order.append(node)
        for nxt in graph[node]:
          indegree[nxt] -= 1
          if indegree[nxt] == 0:
            q.append(nxt)
      return order if len(order) == len(graph) else []

    item_order = topo_sort(item_graph, item_indegree)
    group_order = topo_sort(group_graph, group_indegree)

    if not item_order or not group_order:
      return []

    grouped_items = defaultdict(list)
    for item in item_order:
      grouped_items[group[item]].append(item)

    res = []
    for grp in group_order:
      res.extend(grouped_items[grp])

    return res

