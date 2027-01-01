# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float("-inf")
        def dfs(node):
            nonlocal res
            if not node:
                return 0
            leftVal = dfs(node.left)
            rightVal = dfs(node.right)
            terminalPath = node.val + leftVal + rightVal
            val = max(
                node.val,
                node.val + leftVal,
                node.val + rightVal
            )
            res = max(res, val, terminalPath)
            return val
        dfs(root)
        return res