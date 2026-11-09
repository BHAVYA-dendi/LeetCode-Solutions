from typing import List
from bisect import bisect_left, insort
import heapq

class Solution:
    def busiestServers(self, k: int, arrival: List[int], load: List[int]) -> List[int]:
        available = list(range(k))
        busy = []
        count = [0] * k

        for i in range(len(arrival)):
            time = arrival[i]

            # Release servers that have finished
            while busy and busy[0][0] <= time:
                _, server = heapq.heappop(busy)
                insort(available, server)

            if not available:
                continue

            # Find the first available server >= i % k
            target = i % k
            pos = bisect_left(available, target)

            if pos == len(available):
                server = available.pop(0)
            else:
                server = available.pop(pos)

            count[server] += 1

            heapq.heappush(busy, (time + load[i], server))

        maximum = max(count)

        return [i for i in range(k) if count[i] == maximum]
