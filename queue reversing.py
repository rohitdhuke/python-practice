from sys import stdin, setrecursionlimit
import queue

setrecursionlimit(10 ** 6)

def reverseQueue(inputQueue) :
    # Your code goes here
    if inputQueue.empty():
        return
    elements=inputQueue.get()
    reverseQueue(inputQueue)
    inputQueue.put(elements)