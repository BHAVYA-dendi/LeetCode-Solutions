from collections import defaultdict


class Solution:

    def findSubtreeSizes(self, parent: list[int], s: str) -> list[int]:
        n = len(parent)
        orig_tree = [[] for _ in range(n)]
        for i in range(1, n):
            orig_tree[parent[i]].append(i)

        new_parent = parent[:]
        last_seen: dict[str, list[int]] = defaultdict(list)

        def dfs_reparent(u: int) -> None:
            ch = s[u]
            if last_seen[ch]:
                new_parent[u] = last_seen[ch][-1]
            last_seen[ch].append(u)

            for v in orig_tree[u]:
                dfs_reparent(v)

            last_seen[ch].pop()

        dfs_reparent(0)

        new_tree = [[] for _ in range(n)]
        for i in range(1, n):
            new_tree[new_parent[i]].append(i)

        ans = [0] * n

        def dfs_size(u: int) -> int:
            size = 1
            for v in new_tree[u]:
                size += dfs_size(v)
            ans[u] = size
            return size

        dfs_size(0)
        return ans

