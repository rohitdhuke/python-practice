class node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def delete_last(self, head):
        current = head
        if head is None:
            return head
        elif head.next is None:
            print(current.data)
            head = None
            return head
        else:
            while current.next.next is not None:
                print(current.data, end='-->')
                current = current.next
            print(current.data, end='-->')
            current.next = None
            print('None')
            return head


node1 = node(10)
node2 = node(20)
node3 = node(30)
node4 = node(40)
node1.next = node2
node2.next = node3
node3.next = node4
new_head = node1.delete_last(node1)