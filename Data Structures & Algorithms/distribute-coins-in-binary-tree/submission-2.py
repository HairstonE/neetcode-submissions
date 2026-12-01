# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        moves = [0]

        def dfs(node):
            if not node:
                return 0

            L = dfs(node.left)
            R = dfs(node.right)
            if node.val == 1:
                moves[0] += abs(L + R)
            else:
                moves[0] += abs(node.val - 1 + L + R)

            return node.val - 1 + L + R

        dfs(root)
        return moves[0]
