class node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def print_node(self, head):
        temp = head
        count = 0
        while temp is not None:
            print(str(temp.data) + '-->', end=' ')
            temp = temp.next
            count += 1
        print('none')
        return f'total node count {count}'


node1 = node(10)
node2 = node(20)
node3 = node(30)
node4 = node(40)
node1.next = node2
node2.next = node3
node3.next = node4
print(node1.print_node(node1))
