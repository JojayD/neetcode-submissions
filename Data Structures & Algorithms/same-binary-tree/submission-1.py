# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #im thinking we can just do a dfs that searches it and compares it and moves each one by one
        res=True
      


        def dfs(p,q):
            nonlocal res
            if not p and not q:
                return True
            if p and not q or not p and q:
                res=False
                return False
            
            left=dfs(p.left, q.left)
            right=dfs(p.right, q.right) 

            if left and right and p.val == q.val:
                return True
            else:
                res=False
                return False

        
        dfs(p,q)
        return res 
