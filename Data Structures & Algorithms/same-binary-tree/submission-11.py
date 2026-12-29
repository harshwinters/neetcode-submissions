# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        want = True
        plist = []
        qlist = []

        def dfs(root, xlist):
            if root is None:
                return None
        
            left = dfs(root.left, xlist)
            right = dfs(root.right, xlist)
            xlist.append(root.val)
            if left is None:
                xlist.append(left)
            else:
                xlist.append(left.val)
            if right is None:
                xlist.append(right)
            else:
                xlist.append(right.val)
            return root

        dfs(p, plist)
        dfs(q, qlist)
        if plist == qlist:
            return True
        return False