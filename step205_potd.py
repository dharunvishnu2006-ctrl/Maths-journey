
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Helper function to build tree
def build(values):
    if not values:
        return None

    nodes = [
        TreeNode(v) if v is not None else None
        for v in values
    ]

    kids = nodes[::-1]
    root = kids.pop()

    for node in nodes:
        if node:
            if kids:
                node.left = kids.pop()
            if kids:
                node.right = kids.pop()

    return root


# BST validation solution
class Solution:
    def isValidBST(self, root):

        def check(node, low, high):
            if node is None:
                return True

            if node.val <= low or node.val >= high:
                return False

            return (
                check(node.left, low, node.val)
                and check(node.right, node.val, high)
            )

        return check(root, float('-inf'), float('inf'))


# Test cases
sol = Solution()

tests = [
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([2, 2, 2], False),
    ([5, 4, 6, None, None, 3, 7], False),
    ([], True),
    ([1], True)
]

for values, expected in tests:
    root = build(values)
    result = sol.isValidBST(root)

    print(
        values,
        "=>",
        result,
        "| Expected:",
        expected
    )
