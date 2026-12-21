class BinaryTreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def isBST3(root, min_range=-100000, max_range=100000):
    if root is None:                                      # Line A
        return True                                       # Line B
    if root.data < min_range or root.data > max_range:    # Line C
        return False                                      # Line D
    isLeft = isBST3(root.left, min_range, root.data - 1)  # Line E
    isRight = isBST3(root.right, root.data, max_range)    # Line F
    return isLeft and isRight                             # Line G

# --- Main Execution ---
# Step 0: Create the tree in memory
root = BinaryTreeNode(10)
root.left = BinaryTreeNode(5)
root.right = BinaryTreeNode(15)
root.right.left = BinaryTreeNode(12)

# Start checking BST
result = isBST3(root)
print(result)
