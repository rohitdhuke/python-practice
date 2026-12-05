
def reverseKElements(inputQueue, k):
    n = inputQueue.qsize()

    def reverseFirstK(q, k):
        if k == 0:
            return

        element = q.get()
        reverseFirstK(q, k - 1)
        q.put(element)

    # Reverse first K elements
    reverseFirstK(inputQueue, k)

    # Move remaining N-K elements to the rear
    for i in range(n - k):
        inputQueue.put(inputQueue.get())

    return inputQueue
