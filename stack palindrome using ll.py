class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def isPalindrome(head):
    stack = []
    temp = head

    # Push all elements into Stack
    while temp is not None:
        stack.append(temp.data)
        temp = temp.next

    # Compare while traversing again
    temp = head

    while temp is not None:

        element = stack.pop()

        if temp.data != element:
            return False

        temp = temp.next

    return True


# Create linked list
n1 = Node(1)
n2 = Node(2)
n3 = Node(3)
n4 = Node(2)
n5 = Node(1)

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5

head = n1

print(isPalindrome(head))