class BinaryNodeTree:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def treeinput():
    rootdata = int(input())
    if rootdata == -1:
        return None
    root = BinaryNodeTree(rootdata)
    root.left = treeinput()
    root.right = treeinput()
    return root


def printtreedetail(root):
    if root is None:
        return
    print(root.data, end=":")
    if root.left is not None:
        print(f"L: {root.left.data}", end=",")
    if root.right is not None:
        print(f"R: {root.right.data}", end="")
    print()
    printtreedetail(root.left)
    printtreedetail(root.right)


def numnodes(root):
    if root is None:
        return 0
    leftcount = numnodes(root.left)
    rightcount = numnodes(root.right)
    return leftcount + rightcount + 1


root = treeinput()
printtreedetail(root)
print(numnodes(root))