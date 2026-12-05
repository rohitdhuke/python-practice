def deleteAlternateNodes(head):
    curr = head
    while curr is not None and curr.next is not None:
        curr.next = curr.next.next
        curr = curr.next
