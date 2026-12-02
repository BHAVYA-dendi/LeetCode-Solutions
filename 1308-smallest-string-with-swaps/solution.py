from collections import defaultdict
from typing import List


class Solution:

  def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
    n = len(s)
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
      while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
      return x

    def union(x: int, y: int) -> None:
      rx, ry = find(x), find(y)
      if rx != ry:
        if rank[rx] < rank[ry]:
          parent[rx] = ry
        elif rank[rx] > rank[ry]:
          parent[ry] = rx
        else:
          parent[ry] = rx
          rank[rx] += 1

    for u, v in pairs:
      union(u, v)

    groups = defaultdict(list)
    for i in range(n):
      groups[find(i)].append(i)

    res = list(s)
    for indices in groups.values():
      chars = sorted(res[i] for i in indices)
      for idx, ch in zip(indices, chars):
        res[idx] = ch

    return "".join(res)

