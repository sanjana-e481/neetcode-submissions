# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        finalList = []
        def inorder(root)-> List[int]:
            listInOrder = []
            if not root:
                return []   
            listInOrder.extend(inorder(root.left))
            listInOrder.append(root.val)
            listInOrder.extend(inorder(root.right))
            return listInOrder

        finalList = inorder(root)    

        return finalList[k - 1]