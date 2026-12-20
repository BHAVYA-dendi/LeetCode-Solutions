from typing import List, Optional


class Solution:

  def buildTree(
      self, inorder: List[int], postorder: List[int]
  ) -> Optional[TreeNode]:
    idx_map = {val: i for i, val in enumerate(inorder)}

    def build(left: int, right: int) -> Optional[TreeNode]:
      if left > right:
        return None

      val = postorder.pop()
      mid = idx_map[val]
      root = TreeNode(val)
      root.right = build(mid + 1, right)
      root.left = build(left, mid - 1)
      return root

    return build(0, len(inorder) - 1)

