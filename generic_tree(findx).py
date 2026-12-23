from collections import deque
from sys import stdin, setrecursionlimit

setrecursionlimit(10**6)


class treeNode:
    def __init__(self, data):
        self.data = data
        self.children = []

    def __str__(self):
        return str(self.data)


def containsX_bfs(tree, x):
    if tree is None:
        return False

    q = deque([tree])
    popleft = q.popleft
    while q:
        node = popleft()
        if node.data == x:
            return True
        if node.children:
            q.extend(node.children)

    return False


def createLevelWiseTree(arr):
    if not arr:
        return None

    root = treeNode(int(arr[0]))
    q = deque([root])
    size = len(arr)
    i = 1

    while i < size and q:
        parent = q.popleft()
        childCount = int(arr[i])
        i += 1

        end = min(i + childCount, size)
        for j in range(i, end):
            temp = treeNode(int(arr[j]))
            parent.children.append(temp)
            q.append(temp)

        i += childCount

    return root


# Main
arr = [int(x) for x in stdin.readline().strip().split()]
x = int(stdin.readline().strip())
tree = createLevelWiseTree(arr)

if containsX_bfs(tree, x):
    print("true")
else:
    print("false")