
from typing import List
from collections import deque

class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque()
        seen = set()

        def dfs(r, c):
            if (r < 0 or r >= n or c < 0 or c >= n
                    or grid[r][c] == 0 or (r, c) in seen):
                return

            seen.add((r, c))
            q.append((r, c))

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                dfs(r + dr, c + dc)

        found = False
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r, c)
                    found = True
                    break
            if found:
                break

        steps = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < n and 0 <= nc < n:
                        if (nr, nc) in seen:
                            continue
                        if grid[nr][nc] == 1:
                            return steps

                        seen.add((nr, nc))
                        q.append((nr, nc))

            steps += 1

        return -1

