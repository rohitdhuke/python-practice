class node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def remove(self, head, pos):
        if head is None:
            return None
        elif pos == 0:
            return head.next
        current = head
        idx = 0
        while current is not None:
            if idx == pos:
                previous.next = current.next
                break
                # print(current.data,end='-->')
            else:
                previous = current
                current = current.next
                idx += 1

        return head


def display(head):
    current = head
    while current is not None:
        print(current.data, end='-->')
        current = current.next
    print('None')


node1 = node(10)
node2 = node(20)
node3 = node(30)
node4 = node(40)
node5 = node(50)
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
new_head = node1.remove(node1, 0)
display(new_head)