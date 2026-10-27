class node:
    def __init__(self,data):
        self.data = data
        self.next = None
    def find_idx(self,head,i):
        idx = 0
        temp = head
        while temp != None:
            if idx==i:
                print(temp.data)
                break
            temp = temp.next
            idx+=1
node1=node(10)
node2=node(20)
node3=node(30)
node4=node(40)
node1.next=node2
node2.next=node3
node3.next=node4
node1.find_idx(node1,0)