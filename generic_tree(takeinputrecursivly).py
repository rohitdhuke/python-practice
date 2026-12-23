class generic_tree:
    def __init__(self,data):
        self.data = data
        self.children = []
    def print_gen_detailed(self,root):
        if root==None:
            return
        print(root.data,':',end='')
        #this loop for roots
        for child in root.children:
            print(child.data,',',end='')
        print()
        #this loop for roots child
        for child in root.children:
            self.print_gen_detailed(child)
    def take_input(self):
        root_data=int(input('Enter Root data'))
        if root_data==-1:
            return None
        root=generic_tree(root_data)
        children_count=int(input(f'Enter no of children for {root_data}:'))
        for i in range (children_count):
            child=self.take_input()
            root.children.append(child)
        return root
gt=generic_tree(0)
root=gt.take_input()
gt.print_gen_detailed(root)


