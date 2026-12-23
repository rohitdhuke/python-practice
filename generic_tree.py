class gen_tree:
    def __init__(self,data):
        self.data = data
        self.children = list()
    def print_gen(self, root):
        #this is not a base case
        if root==None:
            return
        print(root.data)
        for child in root.children:
            self.print_gen(child)

    def print_gen_detailed(self, root):
        if root==None:
            return
        print(root.data,end=':')
        for child in root.children:
            print(child.data,end=',')
        print()
        for child in root.children:
            self.print_gen_detailed(child)


n1=gen_tree(1)
n2=gen_tree(2)
n3=gen_tree(3)
n4=gen_tree(4)
n5=gen_tree(5)
n6=gen_tree(6)
n7=gen_tree(7)
n1.children.append(n2)
n1.children.append(n3)
n1.children.append(n4)
n1.children.append(n5)
n3.children.append(n6)
n3.children.append(n7)
n1.print_gen(n1)
n1.print_gen_detailed(n1)


