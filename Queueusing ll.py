class Node :

    def __init__(self, data) :
        self.data = data
        self.next = None


class Queue :

    #Define data members and __init__()
    def __init__(self):
        self.__head=None
        self.__tail=None
        self.__count=0
    '''----------------- Public Functions of Stack -----------------'''

    def getSize(self) :
        #Implement the getSize() function
        return self.__count

    def isEmpty(self) :
        #Implement the isEmpty() function
        return self.getSize()==0

    def enqueue(self, data) :
        #Implement the enqueue(element) function
        newnode=Node(data)
        if self.__head is None:
            self.__head=newnode
            self.__tail=newnode
        else:
            self.__tail.next=newnode
            self.__tail=newnode
        self.__count+=1

    def dequeue(self) :
        #Implement the dequeue() function
        if self.__head is None:
            return-1
        element=self.__head
        self.__head=self.__head.next
        if self.__head is None:
            self.__tail=None
        self.__count-=1
        return element.data
    def front(self) :
        #Implement the front() function
        if self.__head is None:
            return -1
        else:
            return self.__head.data

q=Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
q.enqueue(5)
print(q.getSize())
while q.isEmpty() is False:
    print(q.front())
    q.dequeue()
print(q.dequeue())