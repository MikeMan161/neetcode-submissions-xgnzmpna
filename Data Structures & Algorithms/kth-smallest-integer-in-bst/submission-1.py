# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        counter = 0
        output = 0

        def traversal(root):
            nonlocal counter
            nonlocal output
            if not root:
                return

            traversal(root.left)

            counter += 1
            if counter == k:
                output = root.val
            
            traversal(root.right)

            return

        traversal(root)
        return output