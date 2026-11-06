from typing import List

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda log: log[1])

        indexed_queries = sorted((q, i) for i, q in enumerate(queries))
        result = [0] * len(queries)

        left = right = 0
        active = {}
        inactive = n

        for q, idx in indexed_queries:
            start = q - x

            # Add logs within the query time window
            while right < len(logs) and logs[right][1] <= q:
                server = logs[right][0]
                active[server] = active.get(server, 0) + 1

                if active[server] == 1:
                    inactive -= 1

                right += 1

            # Remove logs older than the window
            while left < right and logs[left][1] < start:
                server = logs[left][0]
                active[server] -= 1

                if active[server] == 0:
                    del active[server]
                    inactive += 1

                left += 1

            result[idx] = inactive

        return result
