class node:
    def __init__(self,data):
        self.data=data
        self.next=None
    def insert(self,head,N):
        new_node=node(N)
        new_node.next=head
        head=new_node
        current=head
        while current is not None:
            print(current.data,end='-->')
            current=current.next
        print('none')
        return head
node1=node(10)
node2=node(20)
node3=node(30)
node4=node(40)
node1.next=node2
node2.next=node3
node3.next=node4
new_head=node1.insert(node1,50)