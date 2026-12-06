"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        origToCopy = {}
        def dfs(node):
            if node in origToCopy: # has been cloned
                return origToCopy[node] # return the copy

            copy = Node(node.val)
            origToCopy[node] = copy

            for neighbor in node.neighbors:
                copyNei = dfs(neighbor)
                copy.neighbors.append(copyNei)
            return copy
        return dfs(node)
    