class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def reverselink(self, head):
        if head is None or head.next is None:
            return head
        newhead = self.reverselink(head.next)
        head.next.next = head
        head.next = None
        return newhead


node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
node5 = Node(50)
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
result = node1.reverselink(node1)
current = result
while current is not None:
    print(current.data, end='-->')
    current = current.next
print('none')
