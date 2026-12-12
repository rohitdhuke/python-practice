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

    def isbalanced(self,root):
        if root==None:
            return True

        lh=self.height(root.left)
        rh=self.height(root.right)

        if lh-rh>1 or rh-lh>1:
            return False

        leftbalanced=self.isbalanced(root.left)
        rightbalanced=self.isbalanced(root.right)

        if leftbalanced and rightbalanced:
            return True
        else:
            return False

    def height(self,root):
        if root==None:
            return 0
        return 1+max(self.height(root.left),self.height(root.right))


ln=leafnode(0)
root=ln.take_input()

ln.print_nodes(root)

print(ln.isbalanced(root))