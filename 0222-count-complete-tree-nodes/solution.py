from typing import Optional


class Solution:

  def countNodes(self, root: Optional[TreeNode]) -> int:
    def left_depth(node: Optional[TreeNode]) -> int:
      depth = 0
      while node:
        depth += 1
        node = node.left
      return depth

    total = 0
    curr = root
    while curr:
      left_h = left_depth(curr.left)
      right_h = left_depth(curr.right)
      if left_h == right_h:
        total += 1 << left_h
        curr = curr.right
      else:
        total += 1 << right_h
        curr = curr.left

    return total

