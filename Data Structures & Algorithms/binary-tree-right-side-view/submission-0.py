# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q1 = deque()
        finalList = []
        if root:
            q1.append(root)

        while len(q1) > 0:
            q2 = deque()
            for i in range(len(q1)):
                current = q1.popleft()
                if current.left:
                    q1.append(current.left)
                if current.right:
                    q1.append(current.right) 
                q2.append(current.val)       
            finalList.append(q2.pop())
        return finalList    