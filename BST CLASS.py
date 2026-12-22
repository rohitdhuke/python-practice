class BinaryTreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        # Initialize an empty BST with root as None and 0 nodes
        self.root = None
        self.numNodes = 0

    # ----------------- PRINT TREE -----------------
    def printTree(self):
        self.printtreehelper(self.root)

    def printtreehelper(self, root):
        # Base case: stop recursion when reaching an empty node
        if root == None:
            return

        # Print current node's data followed by ':'
        if root != None:
            print(root.data, end=':')

        # Print left child's data if it exists (with trailing comma)
        if root.left != None:
            print(f"L:{root.left.data},", end='')

        # Print right child's data if it exists
        if root.right != None:
            print(f"R:{root.right.data}", end='')

        # Move to a new line before printing children
        print()

        # Recursively print left and right subtrees (preorder)
        self.printtreehelper(root.left)
        self.printtreehelper(root.right)

    # ----------------- SEARCH -----------------
    def search(self, data):
        return self.searchhelper(self.root, data)

    def searchhelper(self, root, data):
        # Base case: reached empty branch, value not found
        if root == None:
            return False

        # Target value found
        if root.data == data:
            return True

        # Search left subtree if data is smaller, else search right subtree
        if root.data > data:
            return self.searchhelper(root.left, data)
        else:
            return self.searchhelper(root.right, data)

            # ----------------- INSERT -----------------

    def insert(self, data):
        # Update self.root in case the tree was initially empty
        self.root = self.inserthelper(self.root, data)
        self.numNodes += 1

    def inserthelper(self, root, data):
        # Base case: found the empty spot, create and return the new node
        if root == None:
            root = BinaryTreeNode(data)
            return root

        # Duplicates (<=) go into the left subtree; larger values go right
        if data <= root.data:
            root.left = self.inserthelper(root.left, data)
        if data > root.data:
            root.right = self.inserthelper(root.right, data)

        # Return current node to keep parent-child links connected
        return root

    # ----------------- DELETE -----------------
    def delete(self, data):
        # Helper returns (True/False if deleted, updated subtree root)
        deleted, newRoot = self.deletehelper(self.root, data)
        if deleted:
            self.numNodes -= 1
        self.root = newRoot
        return deleted

    def deletehelper(self, root, data):
        # Base case: value does not exist in the tree
        if root is None:
            return False, None

        # Traverse left or right to find the target node
        if data < root.data:
            deleted, newLeft = self.deletehelper(root.left, data)
            root.left = newLeft
            return deleted, root

        if data > root.data:
            deleted, newRight = self.deletehelper(root.right, data)
            root.right = newRight
            return deleted, root

        # Target node found (root.data == data):
        # Case 1: Leaf node (no children)
        if root.left is None and root.right is None:
            return True, None

        # Case 2: Only one child exists -> replace node with its existing child
        if root.left is None:
            return True, root.right
        if root.right is None:
            return True, root.left

        # Case 3: Both children exist -> replace with smallest node in right subtree
        replacement = self.minNode(root.right)
        root.data = replacement
        deleted, newRight = self.deletehelper(root.right, replacement)
        root.right = newRight
        return True, root

    def minNode(self, root):
        # Find the leftmost (minimum) value in the given subtree
        if root is None:
            return 100000000
        if root.left is None:
            return root.data
        return self.minNode(root.left)

    # ----------------- COUNT -----------------
    def count(self):
        # Return total number of nodes in O(1) time
        return self.numNodes


# ----------------- REGULAR TEST CODE -----------------
b = BST()

# 1. Insert elements
b.insert(10)
b.insert(5)
b.insert(15)
b.insert(2)
b.insert(7)
b.insert(12)
b.insert(20)

print("Initial Tree:")
b.printTree()
print("Total Nodes:", b.count())

# 2. Search elements
print("\nSearch 7:", b.search(7))  # Expected: True
print("Search 99:", b.search(99))  # Expected: False

# 3. Delete elements (Leaf, 1 Child, and 2 Children cases)
print("\nDeleting 2 (Leaf):", b.delete(2))
print("Deleting 10 (Root with 2 children):", b.delete(10))

print("\nTree After Deletions:")
b.printTree()
print("Total Nodes:", b.count())
