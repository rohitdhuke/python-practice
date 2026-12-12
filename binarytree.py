# custom input
class BinaryNodeTree:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
    def printtree(self,root):
        if root== None:
            return
        print(root.data,end=':')
        if root.left != None:
            print('L',root.left.data,end=',')
        if root.right != None:
            print('R',root.right.data,end='')
        print()
        self.printtree(root.left)
        self.printtree(root.right)
    def treeinput(self):
        rootdata=int(input("Enter data"))
        if rootdata==-1:
            return
        node=BinaryNodeTree(rootdata)
        lefttree=self.treeinput()
        righttree=self.treeinput()
        node.left=lefttree
        node.right=righttree
        return node
# bnt1=BinaryNodeTree(10)
# bnt2=BinaryNodeTree(20)
# bnt3=BinaryNodeTree(30)
# bnt4=BinaryNodeTree(40)
# bnt5=BinaryNodeTree(50)
# bnt1.left=bnt2
# bnt1.right=bnt3
# bnt2.left=bnt4
# bnt2.right=bnt5
bnt = BinaryNodeTree(0)
root = bnt.treeinput()
bnt.printtree(root)