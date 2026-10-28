class node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def insert(self, head, n):
        new_node = node(n)
        new_node.next = head
        head = new_node
        return head

    def show_node(self, head):
        current = head
        while current is not None:
            print(current.data, end='-->')
            current = current.next
        print('None')


node1 = node(10)
node2 = node(20)
node3 = node(30)
node4 = node(40)
node1.next = node2
node2.next = node3
node3.next = node4
new_head = node1.insert(node1, 50)
new_head = node1.insert(new_head, 500)
node1.show_node(new_head)