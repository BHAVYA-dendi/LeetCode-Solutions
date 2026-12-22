from typing import List


class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        state = [0] * n

        def is_safe(node: int) -> bool:
            if state[node] != 0:
                return state[node] == 2
            state[node] = 1
            for nxt in graph[node]:
                if not is_safe(nxt):
                    return False
            state[node] = 2
            return True

        return [i for i in range(n) if is_safe(i)]

