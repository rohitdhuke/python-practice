class leafnode:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

    def take_input(self):
        rootdata=int(input())
        if rootdata==-1:
            return
        root=leafnode(rootdata)
        left_root=self.take_input()
        right_root=self.take_input()
        root.left=left_root
        root.right=right_root
        return root

    def print_nodes(self,root):
        if root==None:
            return
        print(root.data,end=':')
        if root.left!=None:
            print('L:',root.left.data,end=',')
        if root.right!=None:
            print('R:',root.right.data,end='')
        print()
        self.print_nodes(root.left)
        self.print_nodes(root.right)

    def remove_leaf(self,root):
        if root==None:
            return None
        if root.left==None and root.right==None:
            return None
        root.left=self.remove_leaf(root.left)
        root.right=self.remove_leaf(root.right)
        return root

    def mirrorBinaryTree(self,root):
        if root==None:
            return
        root.left,root.right=root.right,root.left
        self.mirrorBinaryTree(root.left)
        self.mirrorBinaryTree(root.right)
        return root


ln=leafnode(0)

root=ln.take_input()

print("Original Tree:")
ln.print_nodes(root)

root=ln.mirrorBinaryTree(root)

print("Mirror Tree:")
ln.print_nodes(root)