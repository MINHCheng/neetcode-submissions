# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        #queue to get level
        if root is None:
            return []
        q = collections.deque()
        q.append((1, root))

        cur = 0
        prev = root
        res = []

        while q:
            level, node = q.popleft()
            if level > cur+1:
                cur +=1 
                res.append(prev.val)
            if node.left is not None:
                q.append((level + 1, node.left))
            if node.right is not None:
                q.append((level + 1, node.right))
            prev = node
        res.append(prev.val)
        return res 
