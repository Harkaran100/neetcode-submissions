# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(lowerB,upperB,root):
            #base case
            if not root:
                return True
            if root.val >= upperB or root.val <= lowerB:
                return False
            # dfs
            left = dfs(lowerB,root.val,root.left)
            right = dfs(root.val,upperB,root.right)

            return (left and right)
        

        return dfs(float('-inf'),float('inf'),root)
        