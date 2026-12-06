# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # this is a binary search tree so wjere 1 is great and other is less then or one is root that is lowest common
        # can do iteratvily

        while root:
            if (p.val > root.val or q.val > root.val) and (p.val < root.val or q.val < root.val):
                return root
            elif (p.val == root.val) or q.val == root.val:
                return root
            elif ((p.val and q.val) > root.val):
                root = root.right
            else:
                root = root.left
            
        