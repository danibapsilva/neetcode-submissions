# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(
        self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode'
    ) -> 'TreeNode':
        if root is None or root == p or root == q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right:
            return root

        return left if left else right

        # recursive way to 'find the split', essentially we check both the left and right side in
        # there entirety using dfs, base case is that we either reached nothing, root = None, or
        # we found one of the target nodes, root == p or root == q, in any of those 3 base cases
        # we simply return/report back p the tree, that node or None. If we found both left and
        # right, it means that at the current node we are dfs from, we have found both of the
        # target children nodes, and that node is the LCA so we return it, otherwise if we
        # found either node or neither node, we return it with return left if left else right,
        # again reporting up the tree back to its parent nodes, that they either found one of
        # the targets, or nothing at all and to disregard that entire side/section of the tree