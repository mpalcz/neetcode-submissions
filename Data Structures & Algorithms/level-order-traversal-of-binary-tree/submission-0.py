# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque([root])
        subqueue = deque()
        index = 0
        levels = []
        while queue or subqueue:
            if not queue:
                queue = subqueue
                subqueue = deque()
                index += 1
            curr = queue.popleft()
            if not curr:
                continue
            if index == len(levels):
                levels.append([])
            levels[index].append(curr.val)
            subqueue.append(curr.left)
            subqueue.append(curr.right)
        return levels