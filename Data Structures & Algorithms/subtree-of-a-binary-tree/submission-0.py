class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def dfs(root, subRoot):
            if not root and not subRoot:
                return True

            if not root and subRoot or root and not subRoot:
                return False

            left = dfs(root.left, subRoot.left)
            right = dfs(root.right, subRoot.right)

            if left and right and root.val == subRoot.val:
                return True
            else:
                return False

        if not root:
            return False

        if dfs(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)