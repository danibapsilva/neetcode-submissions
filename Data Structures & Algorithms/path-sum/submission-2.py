# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        def dfs(root: Optional[TreeNode], need: int):
            if not root:
                return False
            
            left, right = root.left, root.right
            need -= root.val
            if not left and not right:
                return not need
            
            return dfs(left, need) or dfs(right, need)

        return dfs(root, targetSum)