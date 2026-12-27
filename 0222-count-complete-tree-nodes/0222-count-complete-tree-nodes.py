
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if not root:
            return 0 
        lh = 0 
        curr = root 
        while curr:
            lh += 1
            curr = curr.left
        rh = 0 
        curr = root
        while curr:
            rh += 1
            curr = curr.right
        if lh == rh:
            return (1<<lh) - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
        