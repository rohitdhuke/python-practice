class Stack:
    def __init__(self):
        self.__data = []

    def push(self, item):
        self.__data.append(item)

    def pop(self):
        if self.isEmpty():
            return -1
        return self.__data.pop()

    def top(self):
        if self.isEmpty():
            return -1
        return self.__data[-1]

    def size(self):
        return len(self.__data)

    def isEmpty(self):
        return len(self.__data) == 0


s = Stack()

s.push(5)
s.push(10)
s.push(15)
s.push(20)

print(s.top())
print(s.size())
print(s.isEmpty())

while not s.isEmpty():
    print(s.pop())