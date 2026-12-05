class Queue:
    def __init__(self):
        self.stack1=[]
        self.stack2=[]
    def enqueue(self,data):
        self.stack1.append(data)
        return True
    def dequeue(self):
        if len(self.stack1)==0 and len(self.stack2)==0:
            return -1
        if len(self.stack2)!=0:
            return self.stack2.pop()
        else:
            while len(self.stack1)!=0:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop()
q=Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print(q.dequeue())  # 10
print(q.dequeue())  # 20
print(q.dequeue())  # 30
print(q.dequeue())  # -1