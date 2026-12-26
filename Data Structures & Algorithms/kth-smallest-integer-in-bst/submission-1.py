# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #observations k can never be invalid because k is always less than the amount of nodes in the tree
        #im thinking for this we can do a in order traversal 
        # we know that for an in order travesal if for a binary tree it will
        ans = []
        def dfs(root):
            if not root:
                return None

            dfs(root.left)
            ans.append(root.val)
            dfs(root.right)

        dfs(root)
        return ans[k-1]

