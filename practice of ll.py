class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def lasttofirst(self,head,n):
        if head==None:
            return None
        elif n==0:
            return head

        count=0
        current=head
        tail=head
        while current is not None:
            count+=1
            tail=current
            current=current.next
        if n==count:
            return head

        newtail=count - n -1
        current=head
        for i in range(newtail):
            current=current.next
        newhead = current.next
        current.next = None
        tail.next = head
        return newhead