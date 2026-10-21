
from typing import List

class Solution:
    def findTheCity(
        self,
        n: int,
        edges: List[List[int]],
        distanceThreshold: int
    ) -> int:
        INF = float("inf")
        dist = [[INF] * n for _ in range(n)]

        for i in range(n):
            dist[i][i] = 0

        for u, v, w in edges:
            dist[u][v] = w
            dist[v][u] = w

        for k in range(n):
            for i in range(n):
                for j in range(n):
                    dist[i][j] = min(
                        dist[i][j],
                        dist[i][k] + dist[k][j]
                    )

        best_city = -1
        fewest = n

        for i in range(n):
            count = sum(
                dist[i][j] <= distanceThreshold
                for j in range(n) if j != i
            )

            if count <= fewest:
                fewest = count
                best_city = i

        return best_city

