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

        def dfs_p(root):
            if root is None:
                return None
        
            left = dfs_p(root.left)
            right = dfs_p(root.right)
            plist.append(root.val)
            if left is None:
                plist.append(left)
            else:
                plist.append(left.val)
            if right is None:
                plist.append(right)
            else:
                plist.append(right.val)
            return root

        def dfs_q(root):
            if root is None:
                return None
        
            left = dfs_q(root.left)
            right = dfs_q(root.right)
            qlist.append(root.val)
            if left is None:
                qlist.append(left)
            else:
                qlist.append(left.val)
            if right is None:
                qlist.append(right)
            else:
                qlist.append(right.val)
            return root

        dfs_p(p)
        dfs_q(q)
        print(plist)
        print(qlist)
        if plist == qlist:
            return True
        return False