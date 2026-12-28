# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSymmetric(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        if root is None:
            return True
        queue=deque([(root.left,root.right)])
        while queue:
            lefty,righty=queue.popleft()
            if lefty is None and righty is None:
                continue
            
            if lefty is None or righty is None:
                return False
            if lefty.val!=righty.val:
                return False
            queue.append((lefty.left,righty.right))
            queue.append((lefty.right,righty.left))
        return True

        