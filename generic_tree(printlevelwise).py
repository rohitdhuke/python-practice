import sys
from collections import deque


class TreeNode:
    def __init__(self, data):
        # Value stored in the current node
        self.data = data
        # List holding references to all child TreeNode objects
        self.children = []

    def __str__(self):
        # String representation when printing a node directly
        return str(self.data)


def printLevelWiseTree(tree):
    # Guard against an empty tree
    if tree is None:
        return

    # Initialize BFS queue with the root node (deque gives O(1) popleft)
    q = deque([tree])
    # Collect formatted output lines to write all at once (faster than repeated print calls)
    out = []

    while q:
        # Remove the front node in O(1) time
        current = q.popleft()
        children = current.children

        if children:
            # Format as "parent:child1,child2,..."
            out.append(f"{current.data}:{','.join(str(c.data) for c in children)}")
            # Enqueue all direct children to process level by level
            q.extend(children)
        else:
            # Leaf node has no children
            out.append(f"{current.data}:")

    # Flush all lines to stdout in a single I/O operation
    sys.stdout.write("\n".join(out) + "\n")


def createLevelWiseTree(arr):
    # Guard against empty input
    if not arr:
        return None

    # First value is always the root of the tree
    root = TreeNode(int(arr[0]))
    # Queue tracks parent nodes whose children still need to be attached
    q = deque([root])
    size = len(arr)
    # Index pointer moving through the input array
    i = 1

    while i < size and q:
        # Get the next parent node in level order (O(1))
        parent = q.popleft()
        # Next number tells how many direct children this parent has
        child_count = int(arr[i])
        i += 1

        # Clamp end index to avoid IndexError on truncated input
        end = min(i + child_count, size)
        parent_children = parent.children

        # Read each child value, attach it to parent, and enqueue it for later expansion
        for j in range(i, end):
            node = TreeNode(int(arr[j]))
            parent_children.append(node)
            q.append(node)

        # Advance index past all children we just processed
        i += child_count

    return root


def main():
    # Read all input tokens in one fast buffered call
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    # Build the generic tree from level-order input and print it level-wise
    tree = createLevelWiseTree(data)
    printLevelWiseTree(tree)


if __name__ == "__main__":
    main()