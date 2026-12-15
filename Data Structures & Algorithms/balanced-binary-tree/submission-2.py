# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
    #     if root is None:
    #         return True

    #     left_height = self.maxDepth(root.left)
    #     right_height = self.maxDepth(root.right)

    #     return(
    #         abs(left_height - right_height) <= 1
    #         and self.isBalanced(root.left)
    #         and self.isBalanced(root.right)
    #     )
    # def maxDepth(self, root: Optional[TreeNode]) -> int:
    #     if root is None:
    #         return 0 
    #     return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))  
        # def height(node):
        #     if node is None:
        #         return 0

        #     left_height = height(node.left)
        #     if left_height == -1:
        #         return -1

        #     right_height = height(node.right)
        #     if right_height == -1:
        #         return -1

        #     if abs(left_height - right_height) > 1:
        #         return -1

        #     return 1 + max(left_height, right_height)

        # return height(root) != -1

        if root is None:
            return True

        left_height = self.maxDepth(root.left)
        right_height = self.maxDepth(root.right)

        return(
            abs(left_height - right_height) <= 1
            and self.isBalanced(root.left)
            and self.isBalanced(root.right)
        )
    def maxDepth(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return 0

        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return 1 + max(left_depth, right_depth)

        
        