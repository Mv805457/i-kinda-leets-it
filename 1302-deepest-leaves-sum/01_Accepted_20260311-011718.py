# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def height_of_lowest_leaf(self,root):
        if not root:
            return 0
        max_height = 0
        queue = deque([(root, 0)])  # (node, height)
        while queue:
            node, height = queue.popleft()
            if not node.left and not node.right:
                max_height = max(max_height, height)
            if node.left:
                queue.append((node.left, height + 1))
            if node.right:
                queue.append((node.right, height + 1))
        return max_height
    def find_leaves_at_height(self,root, target_height):
        result = []
        def dfs(node, current_height):
            if node is None:
                return
            if node.left is None and node.right is None and current_height == target_height:
                result.append(node.val)
            dfs(node.left, current_height + 1)
            dfs(node.right, current_height + 1)

        dfs(root, 0)
        return result
    def deepestLeavesSum(self, root: Optional[TreeNode]) -> int:
        h=self.height_of_lowest_leaf(root)
        r=self.find_leaves_at_height(root,h)
        return sum(r)
        