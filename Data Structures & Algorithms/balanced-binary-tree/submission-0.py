# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return [True, 0]

            bLeft, hLeft = dfs(node.left)
            bRight, hRight = dfs(node.right)

            hNode = max(hLeft, hRight) + 1
            bNode = bLeft and bRight and abs(hLeft - hRight) <= 1
            return [bNode, hNode]

        return dfs(root)[0]