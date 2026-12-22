from collections import deque
from typing import List


class Solution:
    def possibleBipartition(self, n: int, dislikes: List[List[int]]) -> bool:
        adj = [[] for _ in range(n + 1)]
        for u, v in dislikes:
            adj[u].append(v)
            adj[v].append(u)

        color = [0] * (n + 1)
        for start in range(1, n + 1):
            if color[start] != 0:
                continue
            color[start] = 1
            queue = deque([start])
            while queue:
                node = queue.popleft()
                next_color = -color[node]
                for nxt in adj[node]:
                    if color[nxt] == 0:
                        color[nxt] = next_color
                        queue.append(nxt)
                    elif color[nxt] != next_color:
                        return False

        return True

