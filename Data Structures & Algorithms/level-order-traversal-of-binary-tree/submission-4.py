# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res = []
        queue = deque()

        queue.append(root)
    
        while queue:
            # main logic
            level = len(queue)
            res.append([root.val for root in queue]) # non inclusive, check if can check queue like this
            for i in range(level):
                curr = queue.popleft()
                if curr.left != None:
                    queue.append(curr.left)
                if curr.right != None:
                    queue.append(curr.right)
        
        return res

        # bfs is natural to do since in levels
        # we need a queue, take snapshots of queue and append to res

        # need to implement levels
        