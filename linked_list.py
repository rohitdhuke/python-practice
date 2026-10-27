class node:
    def __init__(self,data):
        self.data = data
        self.next = None
    def display_orders(self,head=None):
        temp_node = head
        while temp_node is not None:
            print(str(temp_node.data) + '->', end=" ")
            temp_node = temp_node.next
        print('None')

node1 = node(1)
node2 = node(2)
node3 = node(3)
node1.next = node2
node2.next = node3
node1.display_orders(node1)