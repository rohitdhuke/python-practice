class leafnode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def take_input(self):
        rootdata = int(input())
        if rootdata == -1:
            return None
        root = leafnode(rootdata)
        left_root = self.take_input()
        right_root = self.take_input()
        root.left = left_root
        root.right = right_root
        return root

    def print_nodes(self, root):
        if root is None:
            return
        print(root.data, end=':')
        if root.left is not None:
            print('L:', root.left.data, end=',')
        if root.right is not None:
            print('R:', root.right.data, end='')
        print()
        self.print_nodes(root.left)
        self.print_nodes(root.right)

    def getheightandcheckedbalanced(self, root):
        if root is None:
            return 0, True
        lh, isleftbalanced = self.getheightandcheckedbalanced(root.left)
        rh, isrightbalanced = self.getheightandcheckedbalanced(root.right)
        h = 1 + max(lh, rh)
        if lh - rh > 1 or rh - lh > 1:
            return h, False
        if isleftbalanced and isrightbalanced:
            return h, True
        else:
            return h, False


# Driver code
ln = leafnode(0)
root = ln.take_input()

print("Original Tree:")
ln.print_nodes(root)

height, is_balanced = ln.getheightandcheckedbalanced(root)
print(f"\nHeight: {height}, Is Balanced: {is_balanced}")
