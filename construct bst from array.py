def constructBST(lst):
    # Base Case: If the list/sublist is empty, return None
    if len(lst) == 0:
        return None

    # Find middle index (picks first mid for even length, exact mid for odd)
    mid = (len(lst) - 1) // 2

    # Create root node with the middle element
    root = BinaryTreeNode(lst[mid])

    # Recursively build and attach left and right subtrees
    root.left = constructBST(lst[:mid])
    root.right = constructBST(lst[mid + 1:])

    # Return the root of the constructed subtree
    return root
