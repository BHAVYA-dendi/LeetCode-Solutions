from typing import List


class Solution:

  def friendRequests(
      self, n: int, restrictions: List[List[int]], requests: List[List[int]]
  ) -> List[bool]:
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
      while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
      return x

    def union(root_x: int, root_y: int) -> None:
      if rank[root_x] < rank[root_y]:
        parent[root_x] = root_y
      elif rank[root_x] > rank[root_y]:
        parent[root_y] = root_x
      else:
        parent[root_y] = root_x
        rank[root_x] += 1

    res = []
    for u, v in requests:
      ru, rv = find(u), find(v)

      if ru == rv:
        res.append(True)
        continue

      valid = True
      for x, y in restrictions:
        rx, ry = find(x), find(y)
        if (rx == ru and ry == rv) or (rx == rv and ry == ru):
          valid = False
          break

      if valid:
        union(ru, rv)
      res.append(valid)

    return res

