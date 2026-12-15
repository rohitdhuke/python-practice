from sys import stdin, setrecursionlimit
import queue

# Increase recursion depth limit to avoid RecursionError on deep trees
setrecursionlimit(10 ** 6)


# Structure used to represent a Binary Tree Node
class BinaryTreeNode:
    def __init__(self, data):
        self.data = data      # Value stored in the node
        self.left = None      # Pointer to the left child node
        self.right = None     # Pointer to the right child node


def printLevelWise(root):
    # Base case: if the tree is empty, nothing to print
    if root is None:
        return

    # Initialize a queue for Breadth-First Search (level-order traversal)
    q = queue.Queue()
    q.put(root)

    # Process nodes level by level until the queue is empty
    while not q.empty():
        # Pop the front node from the queue
        currentNode = q.get()

        # Default child values to -1 (represents None/no child)
        leftval = -1
        rightval = -1

        # If a left child exists, record its value and add it to the queue
        if currentNode.left is not None:
            leftval = currentNode.left.data
            q.put(currentNode.left)

        # If a right child exists, record its value and add it to the queue
        if currentNode.right is not None:
            rightval = currentNode.right.data
            q.put(currentNode.right)

        # Print the current node alongside its left and right child values
        print(f"{currentNode.data}:L:{leftval},R:{rightval}")


# Build a binary tree from space-separated level-order input
def takeInput():
    # Read all space-separated integers from standard input into a list
    levelOrder = list(map(int, stdin.readline().strip().split(" ")))
    start = 0
    length = len(levelOrder)

    # If input only contains -1, the tree is empty
    if length == 1:
        return None

    # Create the root node from the first element and enqueue it
    root = BinaryTreeNode(levelOrder[start])
    start += 1

    q = queue.Queue()
    q.put(root)

    # Assign left and right children to each node in the queue
    while not q.empty():
        currentNode = q.get()

        # Read and attach the left child if it is not -1
        leftChild = levelOrder[start]
        start += 1
        if leftChild != -1:
            leftNode = BinaryTreeNode(leftChild)
            currentNode.left = leftNode
            q.put(leftNode)

        # Read and attach the right child if it is not -1
        rightChild = levelOrder[start]
        start += 1
        if rightChild != -1:
            rightNode = BinaryTreeNode(rightChild)
            currentNode.right = rightNode
            q.put(rightNode)

    return root


# Main driver code
root = takeInput()
printLevelWise(root)
