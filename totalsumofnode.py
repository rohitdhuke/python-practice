class  Node:
    def __init__(self,data):
        self.data = data
        self.next = None
    def total_sum(self,head):
        temp = head
        total = 0
        while temp is not None:
            print(str(temp.data) + '-->', end='')
            total += temp.data
            temp = temp.next
        print()
        return f'total sum of all nodes {total}'
Node1 = Node(10)
Node2 = Node(20)
Node3 = Node(30)
Node4 = Node(40)
Node1.next = Node2
Node2.next = Node3
Node3.next = Node4
print(Node1.total_sum(Node1))

