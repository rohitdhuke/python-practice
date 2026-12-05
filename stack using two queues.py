class Stack:

    # Define data members and __init__()
    def __init__(self):
        self.queue1 = []
        self.queue2 = []

    '''----------------- Public Functions of Stack -----------------'''

    def getSize(self):
        # Implement the getSize() function
        return len(self.queue1)

    def isEmpty(self):
        # Implement the isEmpty() function
        return len(self.queue1) == 0

    def push(self, data):
        # Implement the push(element) function
        self.queue1.append(data)

    def pop(self):
        # Implement the pop() function
        if self.isEmpty():
            return -1
        while len(self.queue1) > 1:
            element = self.queue1.pop(0)
            self.queue2.append(element)
        temp = self.queue1.pop(0)
        self.queue1, self.queue2 = self.queue2, self.queue1
        return temp

    def top(self):
        # Implement the top() function
        if self.isEmpty():
            return -1
        while len(self.queue1) > 1:
            element = self.queue1.pop(0)
            self.queue2.append(element)
        temp = self.queue1.pop(0)
        self.queue2.append(temp)
        self.queue1, self.queue2 = self.queue2, self.queue1
        return temp
