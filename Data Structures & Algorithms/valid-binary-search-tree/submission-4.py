# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        l = float("-inf")
        r = float("inf")
        def valid(r, l, ri):
            if not r: return True
            if r.val>=ri or r.val<=l: return False
            return valid(r.right, r.val, ri) and valid(r.left, l, r.val)
        return valid(root, l, r)