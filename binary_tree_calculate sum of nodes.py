class binarytree:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
    def printtree(self,root ):
        if root==None:
            return
        print(root.data,end=':')
        if root.left!=None:
            print('L',root.left.data,end=',')
        if root.right!=None:
            print('R',root.right.data,end='')
        print()
        self.printtree(root.left)
        self.printtree(root.right)
    def treeinput(self):
        rootdata=int(input('enter the data'))
        if rootdata==-1:
            return
        root=binarytree(rootdata)
        lefttree=self.treeinput()
        righttree=self.treeinput()
        root.left=lefttree
        root.right=righttree
        return root
    def sumofnodes(self,root):
        if root==None:
            return 0
        leftsum=self.sumofnodes(root.left)
        rightsum=self.sumofnodes(root.right)
        return leftsum+rightsum+root.data
bt=binarytree(0)
root=bt.treeinput()
bt.printtree(root)
print('total sum',bt.sumofnodes(root))

