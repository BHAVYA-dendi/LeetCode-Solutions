from collections import defaultdict
from typing import List


class Solution:

  def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
    graph = defaultdict(list)
    degree = defaultdict(int)

    for u, v in pairs:
      graph[u].append(v)
      degree[u] += 1
      degree[v] -= 1

    start = pairs[0][0]
    for node, diff in degree.items():
      if diff == 1:
        start = node
        break

    path = []
    stack = [start]
    while stack:
      curr = stack[-1]
      if graph[curr]:
        stack.append(graph[curr].pop())
      else:
        path.append(stack.pop())

    path.reverse()
    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]

