def arrayEquilibriumIndex(arr, n) :
    rightsum=0
    leftsum=0
    for i in range (n):
        rightsum+=arr[i]
    for i in range(n):
        rightsum-=arr[i]
        if rightsum==leftsum:
            return i
        else:
            leftsum+=arr[i]
    return -1
arr=[1, 4, 9, 3, 2]
n=len(arr)
arrayEquilibriumIndex(arr, n)