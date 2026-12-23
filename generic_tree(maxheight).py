class generic_tree:
    def __init__(self,data):
        self.data = data
        self.children = []

    def print_gen_detailed(self,root):
        if root==None:
            return

        print(root.data,':',end='')

        # This loop prints all immediate children of the current root
        for child in root.children:
            print(child.data,',',end='')

        print()

        # This loop recursively visits each child to print its details
        for child in root.children:
            self.print_gen_detailed(child)

    def take_input(self):
        # Take the current node's data as input
        root_data=int(input('Enter Root data'))

        # -1 indicates that there is no node
        if root_data==-1:
            return None

        # Create a node using the entered data
        root=generic_tree(root_data)

        # Take the number of children for the current node
        children_count=int(input(f'Enter no of children for {root_data}:'))

        # Create each child and attach it to the current root
        for i in range(children_count):
            child=self.take_input()
            root.children.append(child)

        # Return the completed node to its parent recursive call
        return root

    def count_nodes(self,root):
        # Count the current root node
        if root==None:
            return 0
        count=1

        # Visit every child of the current root
        for child in root.children:

            # Recursively count all nodes under this child
            count=count + self.count_nodes(child)

        # Return the total count of current root and its descendants
        return count
    def sumofnodes(self,root):
        if root == None:
            return 0
        total=root.data
        for child in root.children:
            leaftotal=self.sumofnodes(child)
            total += leaftotal
        return total
    def maximum_nodes(self,root):
        if root == None:
            return float('-inf')
        maximum=root.data
        for child in root.children:
            maxi=self.maximum_nodes(child)
            if maximum < maxi:
                maximum=maxi
        return maximum
    def maximum_height(self,root):
        if root == None:
            return 0
        ans=0
        for child in root.children:
            childHeight=self.maximum_height(child)
            ans = max(ans,childHeight)
        return ans + 1

# Create an object to access the class methods
gt=generic_tree(0)

# Build the generic tree
root=gt.take_input()

# Print the tree with its immediate children
gt.print_gen_detailed(root)

# Count and print the total number of nodes
print(gt.count_nodes(root))
print(gt.sumofnodes(root))
print(gt.maximum_nodes(root))
print(gt.maximum_height(root))