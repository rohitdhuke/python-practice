# find and return the height of the tree.
class binarytree:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def printtree(self, root):
        if root == None:
            return
        print(root.data, end=':')
        if root.left != None:
            print('L', root.left.data, end=',')
        if root.right != None:
            print('R', root.right.data, end='')
        print()
        self.printtree(root.left)
        self.printtree(root.right)

    def treeinput(self):
        rootdata = int(input())
        if rootdata == -1:
            return
        root = binarytree(rootdata)
        lefttree = self.treeinput()
        righttree = self.treeinput()
        root.left = lefttree
        root.right = righttree
        return root

    def getsum(self, root):
        if root == None:
            return 0
        leftsum = self.getsum(root.left)
        rightsum = self.getsum(root.right)
        return leftsum + rightsum + root.data

    def height(self, root):
        # Your code goes here
        if root is None:
            return 0
        leftheight = self.height(root.left)
        rightheight = self.height(root.right)
        return 1 + max(leftheight, rightheight)


# Create a dummy instance to call the methods
bt = binarytree(0)

# 1. Build the tree from pre-order input (use -1 for None)
root = bt.treeinput()

# 2. Print the tree structure
bt.printtree(root)

# 3. Calculate and print the total sum
print("Total Sum:", bt.getsum(root))
print("longest path from root to leaf node:", bt.height(root))


