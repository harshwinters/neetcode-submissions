# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        want = []
        final = 0
        def dfs(root):
            nonlocal final
            if root is None:
                return None
            dfs(root.left)
            want.append(root.val)
            if len(want) == k:
                final = want[k-1]
                return want[k-1]
            dfs(root.right)
        
        if dfs(root) is None:
            return want[k-1]
        else:
            return final