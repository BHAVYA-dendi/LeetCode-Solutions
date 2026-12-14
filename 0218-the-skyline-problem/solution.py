import heapq
from typing import List


class Solution:

  def getSkyline(self, buildings: List[List[int]]) -> List[List[int]]:
    events = []
    for left, right, height in buildings:
      events.append((left, -height, right))
      events.append((right, 0, 0))
    events.sort()

    res = [[0, 0]]
    heap = [(0, float("inf"))]

    for x, neg_h, r in events:
      while heap[0][1] <= x:
        heapq.heappop(heap)
      if neg_h:
        heapq.heappush(heap, (neg_h, r))
      if res[-1][1] != -heap[0][0]:
        res.append([x, -heap[0][0]])

    return res[1:]

