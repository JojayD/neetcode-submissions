# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        if not root:
            return None
        
        #what im thinking is that p can be the lowest common ancestor for example p=3 and q=1
        #case 1 the root can be the lowest common ancestor like  

        if root and p.val <= root.val and q.val >= root.val:
            return root

        if root and p.val >= root.val and q.val >= root.val:
            return self.lowestCommonAncestor(root.right,p,q)
        elif root and p.val <= root.val and q.val <= root.val:
            return self.lowestCommonAncestor(root.left,p,q)
        else:
            return root
        

            
            


