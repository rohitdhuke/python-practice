# Problem: Sort the array in ascending order using Selection Sort

arr = [8, 3, 5, 1, 4]

# Outer loop decides the position where
# the next smallest element should be placed
for i in range(len(arr)-1):

    # Assume the current element is the smallest
    min_idx = i

    # Start checking from the element after i
    # and continue until the last element
    for j in range(i + 1, len(arr)):

        # Compare the current minimum element
        # with the element at j
        if arr[min_idx] > arr[j]:

            # If a smaller element is found,
            # store its index in min_idx
            min_idx = j

    # After checking the entire remaining array,
    # swap the smallest element with arr[i]
    arr[i], arr[min_idx] = arr[min_idx], arr[i]

# Print the sorted array
print(arr)

#descending order with selection sort

arr = [12, 5, 9, 20, 3, 15]
for i in range(len(arr)-1):
    max_idx=i
    for j in range(i+1,len(arr)):
        if arr[max_idx] < arr[j]:
            max_idx=j
    arr[i],arr[max_idx]=arr[max_idx],arr[i]
print(arr)

# sort only the first 5 elements of the array in ascending order
arr = [9, 4, 7, 2, 6, 1, 8]
# o/p => [2, 4, 6, 7, 9, 1, 8]

for i in range(0,5):
    min=i
    for j in range(i+1,5):
        if arr[min]>arr[j]:
            min=j
    arr[i],arr[min]=arr[min],arr[i]
print(arr)

# Sort only the last 5 elements in ascending order.
arr = [10, 20, 9, 4, 7, 2, 6]
# o/p=> [10, 20, 2, 4, 6, 7, 9]
for i in range (2,len(arr)-1):
    min=i
    # in inner loop j start from i + 1
    for j in range(i+1,len(arr)):
        if arr[min]>arr[j]:
            min=j
    arr[i],arr[min]=arr[min],arr[i]
print(arr)

# Sort only the elements from index 1 to index 5 in descending order
# Output => [50, 20, 15, 12, 8, 5, 100]

for i in range(1, 5):
    max_idx = i

    # We need 6 because range stops at stop - 1
    # We want index 5, so stop = 6
    for j in range(i + 1, 6):
        if arr[max_idx] < arr[j]:
            max_idx = j

    arr[i], arr[max_idx] = arr[max_idx], arr[i]

print(arr)


# selection sort
arr = [18, 7, 25, 3, 14, 9]
count=0
# j will already checked for i+1 element. thats why it was already sorted
for i in range(len(arr)-1):
    min_idx=i
    for j in range(i+1,len(arr)):
        if arr[min_idx]>arr[j]:
            min_idx=j
    arr[i],arr[min_idx]=arr[min_idx],arr[i]
    count+=1
print(arr,'total swapping',count)

# Insertion Sort.
arr = [8, 5, 3, 9, 2]

# Write your Insertion Sort here
for i in range(1,len(arr)):
    key=arr[i]
    j=i-1
    while j>=0 and arr[j]>key:
        arr[j+1]=arr[j]
        j-=1
    arr[j+1]=key
print(arr)



arr = [12, 7, 4, 10, 2, 8]

# Write Insertion Sort here
for i in range(1,len(arr)):
    key=arr[i]
    j=i-1
    while j >= 0 and arr[j] > key:
        arr[j+1] = arr[j]
        j-=1
    arr[j+1]=key
print(arr)



arr = [12, 7, 4, 10, 2, 8]

# Write Insertion Sort here
for i in range(1,len(arr)):
    key=arr[i]
    j=i-1
    while j >= 0 and arr[j] > key:
        arr[j+1] = arr[j]
        j-=1
    arr[j+1]=key
print(arr)

arr = [5, 12, 3, 9, 1, 7]

# Expected:
# [12, 9, 7, 5, 3, 1]

for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] < key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print(arr)

arr = [11, 4, 8, 2, 9, 5]

# Sort in ascending order using Insertion Sort.
for i in range(1,len(arr)):
    key=arr[i]
    j=i-1
    while j >=0 and arr[j] > key:
        arr[j+1]=arr[j]
        j-=1
    arr[j+1]=key
print(arr)


def merge_sort(arr):
    # Your code here
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    left = merge_sort(left)
    right = merge_sort(right)
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] > right[j]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result


arr = [8, 3, 5, 2, 9, 1]
print(merge_sort(arr))