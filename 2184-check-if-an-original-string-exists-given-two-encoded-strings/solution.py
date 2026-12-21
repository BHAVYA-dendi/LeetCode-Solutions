from functools import cache


class Solution:

  def possiblyEquals(self, s1: str, s2: str) -> bool:
    n, m = len(s1), len(s2)

    @cache
    def solve(i: int, j: int, gap: int) -> bool:
      if i == n and j == m:
        return gap == 0

      if gap <= 0 and i < n and s1[i].isdigit():
        val = 0
        for end in range(i, min(i + 3, n)):
          if not s1[end].isdigit():
            break
          val = val * 10 + int(s1[end])
          if solve(end + 1, j, gap + val):
            return True
        return False

      if gap >= 0 and j < m and s2[j].isdigit():
        val = 0
        for end in range(j, min(j + 3, m)):
          if not s2[end].isdigit():
            break
          val = val * 10 + int(s2[end])
          if solve(i, end + 1, gap - val):
            return True
        return False

      if gap < 0 and i < n:
        return solve(i + 1, j, gap + 1)

      if gap > 0 and j < m:
        return solve(i, j + 1, gap - 1)

      if gap == 0 and i < n and j < m and s1[i] == s2[j]:
        return solve(i + 1, j + 1, 0)

      return False

    return solve(0, 0, 0)

