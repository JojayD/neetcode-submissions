# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """So, how would we figure out when we are done? I'm thinking that to figure this out, we would have to use a q and keep pushing onto it. While the stack is not empty and while the root node is not None, we just keep pushing onto the stack until there's nothing left, and we order it by the way it is traversed. """
        if root is None:
            return []
        res=[[root.val]]
        q = deque()
        q.append(root)
        while q:
            lvl=[]
            
            for i in range(len(q)):
                node = q.popleft()
        
                if node.left:
                    lvl.append(node.left.val)
                    q.append(node.left)
                if node.right:
                    lvl.append(node.right.val)
                    q.append(node.right)
            if len(lvl)>=1:
                res.append(lvl)
            
        return res
            

