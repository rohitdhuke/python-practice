class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
def reversethelink(head):
    if head is None:
        return
    reversethelink(head.next)
    print(head.data,end="-->")

node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
node5 = Node(50)
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
reversethelink(node1)
print('None')

