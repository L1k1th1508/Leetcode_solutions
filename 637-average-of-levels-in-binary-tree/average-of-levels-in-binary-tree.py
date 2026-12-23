# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def averageOfLevels(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[float]
        """
        if root is None:
            return []
        queue=deque([root])
        sumi=0
        arr=[]
        while queue:
            n=len(queue)
            
            for _ in range(n):
                node=queue.popleft()
                sumi=sumi+node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                
            l=float(sumi)/n
            
            arr.append(l)
            sumi=0
        return arr

        