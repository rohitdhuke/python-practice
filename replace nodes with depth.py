class depthnodes:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
    def input_tree(self):
        root_data=int(input())
        if root_data==-1:
            return
        root=depthnodes(root_data)
        lefttree=self.input_tree()
        righttree=self.input_tree()
        root.left=lefttree
        root.right=righttree
        return root
    def depth_node(self,root,depth):
        if root==None:
            return
        root.data=depth
        self.depth_node(root.left,depth+1)
        self.depth_node(root.right,depth+1)
    def print_tree(self,root):
        if root==None:
            return
        print(root.data,end=':')
        if root.left!=None:
            print('L:',root.left.data,end=';')
        if root.right!=None:
            print('R:',root.right.data,end='')
        print()
        self.print_tree(root.left)
        self.print_tree(root.right)

dn=depthnodes(0)
root=dn.input_tree()
dn.depth_node(root,depth=0)
dn.print_tree(root)