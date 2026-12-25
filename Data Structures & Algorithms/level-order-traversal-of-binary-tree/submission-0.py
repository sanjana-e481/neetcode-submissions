# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        q = deque()
        level = 0
        finalList = []

        if root:
            q.append(root)

        while len(q) > 0:
            inLoopList =[]
            for i in range(len(q)):
                current = q.popleft()
                inLoopList.append(current.val)
                if current.left:
                    q.append(current.left)
                if current.right:
                    q.append(current.right)     
            finalList.append(inLoopList)             
        return finalList 