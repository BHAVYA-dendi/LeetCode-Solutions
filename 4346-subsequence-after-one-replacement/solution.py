class Solution:

  def canMakeSubsequence(self, s: str, t: str) -> bool:
    n, m = len(s), len(t)
    if n > m:
      return False

    prefix = [-1] * (n + 1)
    j = 0
    for i in range(n):
      while j < m and t[j] != s[i]:
        j += 1
      if j < m:
        prefix[i + 1] = j
        j += 1
      else:
        break

    suffix = [-1] * (n + 1)
    suffix[n] = m
    j = m - 1
    for i in range(n - 1, -1, -1):
      while j >= 0 and t[j] != s[i]:
        j -= 1
      if j >= 0:
        suffix[i] = j
        j -= 1
      else:
        break

    for i in range(n):
      left = -1 if i == 0 else prefix[i]
      right = suffix[i + 1]
      if (i == 0 or left != -1) and right != -1 and right - left >= 2:
        return True

    return False

