from typing import List


class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        inf = float("inf")
        dist = [inf] * n
        dist[src] = 0

        for _ in range(k + 1):
            next_dist = dist.copy()
            changed = False
            for u, v, price in flights:
                if dist[u] != inf and dist[u] + price < next_dist[v]:
                    next_dist[v] = dist[u] + price
                    changed = True
            dist = next_dist
            if not changed:
                break

        return -1 if dist[dst] == inf else dist[dst]

