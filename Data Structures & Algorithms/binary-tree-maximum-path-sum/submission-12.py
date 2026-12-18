# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        mx=float("-inf")
        if not root:
            return 0
        def dfs(node):
            nonlocal mx
            if not node: return 0
            
            l = dfs(node.left)
            r = dfs(node.right)
            mx = max(mx, l+r+node.val)
            return max(max(l+node.val, 0), r+node.val)
        dfs(root)
        return mx