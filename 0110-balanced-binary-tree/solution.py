from typing import Optional


class Solution:

  def isBalanced(self, root: Optional[TreeNode]) -> bool:
    def height(node: Optional[TreeNode]) -> int:
      if not node:
        return 0

      left = height(node.left)
      if left == -1:
        return -1

      right = height(node.right)
      if right == -1 or abs(left - right) > 1:
        return -1

      return max(left, right) + 1

    return height(root) != -1

