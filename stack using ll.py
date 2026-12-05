class Node:
    def __init__(self, data):
        self.__data = data
        self.next = None


class Stack:
    def __init__(self):
        self.head = None
        self.count = 0

    def push(self, data):
        newnode = Node(data)

        newnode.next = self.head
        self.head = newnode

        self.count += 1

    def pop(self):
        if self.head is None:
            return -1

        element = self.head._Node__data
        self.head = self.head.next

        self.count -= 1
        return element

    def top(self):
        if self.head is None:
            return -1

        return self.head._Node__data

    def size(self):
        return self.count

    def isEmpty(self):
        return self.count == 0


s = Stack()

s.push(10)
s.push(20)
s.push(30)

print(s.top())
print(s.size())

while not s.isEmpty():
    print(s.pop())