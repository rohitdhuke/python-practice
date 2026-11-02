class node:
    def __init__(self, data):
        self.data = data
        self.next = None
    def appendntofirst(self,head,n):
        if n==0 or head == None:
            return head
        slow = head
        fast = head
        prev = head
        for i in range(n):
            if fast is None:
                return head
            fast = fast.next
        while fast.next is not None:
            fast = fast.next
            slow = slow.next
        newhead=slow.next
        slow.next=None
        fast.next = prev
        head=newhead
        return head

    def shownode(self, head):
        curr = head
        while curr is not None:
            print(curr.data, end='-->')
            curr = curr.next
        print('none')

node1 = node(10)
node2 = node(20)
node3 = node(30)
node4 = node(40)
node5 = node(50)
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
result = node1.appendntofirst(node1, 3)
node1.shownode(result)