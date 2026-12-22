class binaryTree:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class bst:
    def __init__(self):
        self.root = None
        self.size = 0

    def print_tree(self):
        self.print_tree_helper(self.root)

    def print_tree_helper(self, root):
        if root == None:
            return
        print(root.data,end='')
        if root.left!=None:
            print(f' L:{root.left.data}',end=':')
        if root.right!=None:
            print(f' R:{root.right.data}',end='')
        print()
        self.print_tree_helper(root.left)
        self.print_tree_helper(root.right)

    def ispresent(self,data):
        return self.ispresent_helper(self.root,data)


    def ispresent_helper(self,root,data):
        if root == None:
            return False
        if root.data == data:
            return True
        if root.data > data:
            return self.ispresent_helper(root.left,data)
        else:
            return self.ispresent_helper(root.right,data)
    def insert(self,data):
        self.root=self.insert_helper(self.root,data)
        self.size+=1
    def insert_helper(self,root,data):
        if root == None:
            node=binaryTree(data)
            return node
        if root.data > data:
            root.left=self.insert_helper(root.left,data)
            return root
        else:
            root.right=self.insert_helper(root.right,data)
            return root
    def count(self):
        return self.size
    def remove(self,data):
        if self.ispresent(data):
            self.root=self.remove_helper(self.root,data)
            self.size -= 1
    def mini(self,root):
        if root == None:
            return
        if root.left==None:
            return root
        return self.mini(root.left)

    def remove_helper(self,root,data):
        if root == None:
            return None
        if root.data < data:
            root.right=self.remove_helper(root.right,data)
        elif root.data > data:
            root.left=self.remove_helper(root.left,data)
        elif root.data == data:
            if root.left==None and root.right==None:
                return None
            if root.left==None and root.right!=None:
                return root.right
            if root.right==None and root.left!=None:
                return root.left
            if root.left!=None and root.right!=None:
                newroot=self.mini(root.right)
                root.data=newroot.data
                result=self.remove_helper(root.right,newroot.data)
                root.right=result
            return root
# Create BST object
b = bst()

# Insert nodes
b.insert(10)
b.insert(5)
b.insert(15)
b.insert(3)
b.insert(7)
b.insert(12)
b.insert(20)

# Print original BST
print("Original BST:")
b.print_tree()

# Count nodes
print("Total nodes:", b.count())

# Search test cases
print("Search 7:", b.ispresent(7))     # True
print("Search 25:", b.ispresent(25))   # False

# Test case 1: Remove leaf node
b.remove(3)
print("\nAfter removing leaf node 3:")
b.print_tree()

# Test case 2: Remove node with one child
b.insert(2)
b.remove(3)  # 3 is already removed; no change
b.remove(5)  # 5 has one child (7, and possibly 2 depending on structure)
print("\nAfter removing node 5:")
b.print_tree()

# Test case 3: Remove node with two children
b.remove(10)
print("\nAfter removing node 10:")
b.print_tree()

# Test case 4: Remove root node
b.remove(15)
print("\nAfter removing node 15:")
b.print_tree()

# Test case 5: Remove a value not present
b.remove(100)
print("\nAfter removing non-existing node 100:")
b.print_tree()

# Final count
print("Final node count:", b.count())








