# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good = 0

        def dfs(root, path):
            nonlocal good
            if root is None:
                return 0
            if not path or root.val >= max(path):
                good += 1
            path.add(root.val)
            leftpath = set()
            rightpath = set()
            leftpath.update(path)
            rightpath.update(path)

            dfs(root.left, leftpath)
            dfs(root.right, rightpath)

        dfs(root, set())
        return good