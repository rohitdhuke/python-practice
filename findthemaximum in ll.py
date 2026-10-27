class node:
    def __init__(self,data):
        self.data = data
        self.next = None
    def find_max(self,head):
        temp = head
        max = head.data
        while temp is not None:
            if temp.data > max:
                max = temp.data
            temp = temp.next
        return max
node1 = node(100)
node2 = node(2)
node3 = node(33)
node4 = node(4)
node1.next = node2
node2.next = node3
node3.next = node4
print(node1.find_max(node1))
