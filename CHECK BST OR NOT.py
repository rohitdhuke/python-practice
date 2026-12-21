def isBST(root, min_val=float('-inf'), max_val=float('inf')):
    # Base Case: An empty tree is a valid BST
    if root is None:
        return True

    # Check if the current node violates the allowed range
    # (Use <= or >= if duplicate values are not allowed)
    if root.data <= min_val or root.data >= max_val:
        return False

    # Recursively check left and right subtrees with updated bounds
    return (isBST(root.left, min_val, root.data) and
            isBST(root.right, root.data, max_val))
