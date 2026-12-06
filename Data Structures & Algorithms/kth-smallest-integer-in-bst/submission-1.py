# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
#RECURSIVE APPROACH
        # result = []
        
        # def inorder(node):
        #     if node is None:
        #         return

        #     inorder(node.left)
        #     result.append(node.val)
        #     inorder(node.right)

        # inorder(root)

        # return result[k-1]

#ITERATIVE APPROACH
        
        stack = []
        current = root
        count = 0

        while current or stack:
            while current:
                stack.append(current)
                current = current.left

            current = stack.pop()
            count += 1
            if count == k:
                return current.val

            current = current.right







        
        