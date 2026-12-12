
class depthnodes:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def input_tree(self):
        root_data = int(input())
        if root_data == -1:
            return None

        root = depthnodes(root_data)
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

    def printNodesWithoutSibling(self, root):
        if root == None:
            return

        if root.left == None and root.right != None:
            print(root.right.data, end=' ')

        if root.right == None and root.left != None:
            print(root.left.data, end=' ')

        self.printNodesWithoutSibling(root.left)
        self.printNodesWithoutSibling(root.right)


dn = depthnodes(0)
root = dn.input_tree()

dn.printNodesWithoutSibling(root)
