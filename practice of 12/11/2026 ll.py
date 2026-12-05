class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def rev(self, head):
        if head is None or head.next is None:
            return head, head
        smallhead, smalltail = self.rev(head.next)
        print(smallhead.data, smalltail.data)
        smalltail.next = head
        # print(smalltail.data)
        head.next = None
        return smallhead, head


node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)
node5 = Node(5)
node6 = Node(6)
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
node5.next = node6
head, tail = node1.rev(node1)
# curr = head
# while curr is not None:
#     print(curr.data, end='-->')
#     curr = curr.next
# print('None')
