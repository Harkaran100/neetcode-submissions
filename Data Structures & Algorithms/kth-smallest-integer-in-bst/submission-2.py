# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # need inorder traversal
        # left, root,right
        result = None

        def dfs(root):
            nonlocal k
            nonlocal result
            # base cases
            if not root:
                return

            dfs(root.left)
            # curr
            k -= 1
            if k == 0:
                result = root.val
            dfs(root.right)
        dfs(root)
        return result
        