# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def largestValues(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        if root is None:
            return  []
        queue=deque([root])
        arr=[]
        maxi=float('-inf')
        while queue:
            for _ in range(len(queue)):
                node=queue.popleft()
                if node.val>maxi:
                    maxi=node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                
            arr.append(maxi)
            maxi=float('-inf')
        return arr

        