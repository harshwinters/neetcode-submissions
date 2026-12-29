# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        want = []
        subroot = []

        def dfs(root):
            if root is None:
                return None
            
            left = dfs(root.left)
            right = dfs(root.right)
            sublist = []
            sublist.append(root.val)
            if left is None:
                sublist.append(None)
            else:
                sublist.append(left.val)
            if right is None:
                sublist.append(None)
            else:
                sublist.append(right.val)
            want.append(sublist)
            
            return root

        def subrootdfs(root):
            if root is None:
                return None
            
            left = subrootdfs(root.left)
            right = subrootdfs(root.right)
            sublist = []
            sublist.append(root.val)
            if left is None:
                sublist.append(None)
            else:
                sublist.append(left.val)
            if right is None:
                sublist.append(None)
            else:
                sublist.append(right.val)
            subroot.append(sublist)
            
            return root
        
        dfs(root)
        subrootdfs(subRoot)
        print(want)
        print(subroot)

        n = len(subroot)

        for i in range(len(want) - n + 1):
            if want[i : i + n] == subroot:
                return True
                break
        return False