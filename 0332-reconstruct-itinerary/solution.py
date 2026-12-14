from collections import defaultdict
from typing import List


class Solution:

  def findItinerary(self, tickets: List[List[str]]) -> List[str]:
    graph = defaultdict(list)
    for src, dst in sorted(tickets, reverse=True):
      graph[src].append(dst)

    route = []
    stack = ["JFK"]

    while stack:
      while graph[stack[-1]]:
        stack.append(graph[stack[-1]].pop())
      route.append(stack.pop())

    return route[::-1]

