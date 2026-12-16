class Solution:

  def longestPalindrome(self, s: str) -> int:
    unpaired = set()
    for ch in s:
      if ch in unpaired:
        unpaired.remove(ch)
      else:
        unpaired.add(ch)
    return len(s) - len(unpaired) + (1 if unpaired else 0)

