class Stack:
    def __init__(self):
        self.data = []
        self.maxsize = 5
        self.top_index = 0

    def push(self, item):
        if self.top_index == self.maxsize:
            print("Stack Overflow")
            return

        self.data.append(item)
        self.top_index += 1

    def pop(self):
        if self.top_index == 0:
            return -1

        self.top_index -= 1
        return self.data.pop()

    def size(self):
        return self.top_index

    def isEmpty(self):
        return self.top_index == 0


s = Stack()

s.push(5)
s.push(10)
s.push(15)

print(s.size())

while not s.isEmpty():
    print(s.pop())