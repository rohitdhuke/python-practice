class depthknodes:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def input_tree(self):
        root_data = int(input())
        if root_data == -1:
            return
        root = depthknodes(root_data)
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

    def depthnodes(self, root, k, d=0):
        if root == None:
            return
        if k == d:
            print(root.data, end=' ')
            return
        self.depthnodes(root.left, k, d + 1)
        self.depthnodes(root.right, k, d + 1)


ln = depthknodes(0)
root = ln.input_tree()
ln.print_tree(root)
k = int(input())
print('nodes at depth:', k)
ln.depthnodes(root, k)

