from typing import List
import heapq

class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        available = [(weight, i) for i, weight in enumerate(servers)]
        heapq.heapify(available)

        busy = []
        result = []
        current_time = 0

        for i, duration in enumerate(tasks):
            current_time = max(current_time, i)

            while busy and busy[0][0] <= current_time:
                _, weight, idx = heapq.heappop(busy)
                heapq.heappush(available, (weight, idx))

            if not available:
                current_time = busy[0][0]

                while busy and busy[0][0] <= current_time:
                    _, weight, idx = heapq.heappop(busy)
                    heapq.heappush(available, (weight, idx))

            weight, idx = heapq.heappop(available)
            result.append(idx)

            heapq.heappush(
                busy,
                (current_time + duration, weight, idx)
            )

        return result
