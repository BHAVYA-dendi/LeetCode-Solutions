from functools import cache
from typing import List, Optional


class Solution:

  def generateTrees(self, n: int) -> List[Optional[TreeNode]]:
    @cache
    def build(start: int, end: int) -> List[Optional[TreeNode]]:
      if start > end:
        return [None]

      trees = []
      for root_val in range(start, end + 1):
        left_trees = build(start, root_val - 1)
        right_trees = build(root_val + 1, end)
        for left in left_trees:
          for right in right_trees:
            trees.append(TreeNode(root_val, left, right))
      return trees

    return build(1, n)

