class BinaryTreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def takeInput():
    rootData = int(input())

    if rootData == -1:
        return None

    root = BinaryTreeNode(rootData)

    root.left = takeInput()
    root.right = takeInput()

    return root


def printTreeInorder(root):
    if root is None:
        return

    printTreeInorder(root.left)
    print(root.data, end=" ")
    printTreeInorder(root.right)


def findPathBST(root, data):
    li = []

    if root is None:
        return li

    if root.data == data:
        li.append(root.data)
        return li

    if data < root.data:
        li = findPathBST(root.left, data)
        if li:
            li.append(root.data)

    elif data > root.data:
        li = findPathBST(root.right, data)
        if li:
            li.append(root.data)

    return li


root = takeInput()

print("Inorder:")
printTreeInorder(root)

data = int(input("\nEnter value to search: "))
print("Path:", findPathBST(root, data))