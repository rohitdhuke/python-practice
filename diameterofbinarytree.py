class leafnode:
    def __init__(self, data):
        # Initialize a tree node with data and empty left/right children
        self.data = data
        self.left = None
        self.right = None

    def take_input(self):
        # Read node value; -1 represents a None (empty) node
        rootdata = int(input())
        if rootdata == -1:
            return None

        # Create the current root node and recursively build left and right subtrees
        root = leafnode(rootdata)
        left_root = self.take_input()
        right_root = self.take_input()
        root.left = left_root
        root.right = right_root
        return root

    def print_nodes(self, root):
        # Base case: do nothing if the node is empty
        if root is None:
            return

        # Print current node's data followed by its left and right child values
        print(root.data, end=':')
        if root.left is not None:
            print('L:', root.left.data, end=',')
        if root.right is not None:
            print('R:', root.right.data, end='')
        print()

        # Recursively print left and right subtrees
        self.print_nodes(root.left)
        self.print_nodes(root.right)

    def height(self, root):
        # Base case: height of an empty tree is 0
        if root is None:
            return 0

        # Recursively find the height of left and right subtrees
        leftheight = self.height(root.left)
        rightheight = self.height(root.right)

        # Height is 1 (current node) plus the taller subtree's height
        return 1 + max(leftheight, rightheight)

    def diameterOfBinaryTree(self, root):
        # Base case: diameter of an empty tree is 0
        if root is None:
            return 0

        # Option 1: Longest path passes through the current root (counted in nodes)
        diameterthroughroot = self.height(root.left) + self.height(root.right) + 1

        # Option 2 & 3: Longest path lies entirely within the left or right subtree
        diameteinleftsubtree = self.diameterOfBinaryTree(root.left)
        diameterinrightsubtree = self.diameterOfBinaryTree(root.right)

        # Return the maximum of all three possibilities
        return max(diameterthroughroot, diameteinleftsubtree, diameterinrightsubtree)


# Driver code
ln = leafnode(0)
root = ln.take_input()

print("Original Tree:")
ln.print_nodes(root)

diameter = ln.diameterOfBinaryTree(root)
print(f"\nDiameter of Binary Tree: {diameter}")
