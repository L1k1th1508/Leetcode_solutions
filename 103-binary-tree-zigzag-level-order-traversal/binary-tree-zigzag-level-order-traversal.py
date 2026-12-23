# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def zigzagLevelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if root is None:
            return []
        queue=deque([root])
        arr=[]
        inside=[]
        depth=0
        while queue:
            n=len(queue)
            depth=depth+1
            for _ in range(n):
                node=queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                inside.append(node.val)
            if depth%2==0:
                inside.reverse()
                arr.append(inside)
            else:
                arr.append(inside)
            inside=[]
        return arr

                    

                


        