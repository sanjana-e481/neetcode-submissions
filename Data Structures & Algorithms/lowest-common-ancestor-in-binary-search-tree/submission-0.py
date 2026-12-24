# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def foo(root, p, q):

            if root.val == p.val or root.val == q.val:
                return root 

            pLeftOf = (p.val < root.val)
            qLeftOf = (q.val < root.val)

            if pLeftOf != qLeftOf:
                return root 

            return foo(root.left,p,q) if pLeftOf else foo(root.right, p, q)

        return foo(root, p, q)