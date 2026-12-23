# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        issubtree = False
        def sametree(root,root2):
            if root is None and root2 is None:
                return True

            if (root is None) or (root2 is None) or root.val != root2.val:
                return False

            return sametree(root.left, root2.left) and sametree(root.right, root2.right)
            

        def dfs(root, subroot):
            nonlocal issubtree
            if not root or issubtree:
                return

            if root.val == subroot.val:
                issubtree = sametree(root, subroot)

            if not issubtree:
                dfs(root.left,subroot)

            if not issubtree:
                dfs(root.right,subroot)
            
        dfs(root,subRoot)
        return issubtree