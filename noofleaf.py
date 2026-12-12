class leafnodes:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def input_tree(self):
        root_data = int(input())
        if root_data == -1:
            return
        root = leafnodes(root_data)
        lefttree = self.input_tree()
        righttree = self.input_tree()
        root.left = lefttree
        root.right = righttree
        return root

    def print_tree(self, root):
        if root == None:
            return
        print(root.data, end=':')
        if root.left != None:
            print('L:', root.left.data, end=';')
        if root.right != None:
            print('R:', root.right.data, end='')
        print()
        self.print_tree(root.left)
        self.print_tree(root.right)

    def numsofleaf(self, root):
        if root == None:
            return 0
        if root.left == None and root.right == None:
            return 1
        leftleaf = self.numsofleaf(root.left)
        rightleaf = self.numsofleaf(root.right)
        return leftleaf + rightleaf


ln = leafnodes(0)
root = ln.input_tree()
ln.print_tree(root)
print('no of leaf nodes are: ', ln.numsofleaf(root))

