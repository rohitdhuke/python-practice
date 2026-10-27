def partition(arr, start, end):
    # Write your code here

    count = 0
    pvt = arr[start]
    i = start + 1
    while i <= end:
        if arr[i] < pvt:
            count += 1
        i += 1
    new_pvt_idx = start + count
    arr[start], arr[new_pvt_idx] = arr[new_pvt_idx], arr[start]

    i = start
    j = end
    while i < new_pvt_idx and j > new_pvt_idx:
        if arr[i] < pvt:
            i += 1
        elif arr[j] >= pvt:
            j -= 1
        else:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1
    return new_pvt_idx


def quick_sort(arr, start, end):
    if start >= end:
        return arr
    pivote_index = partition(arr, start, end)
    quick_sort(arr, start, pivote_index - 1)
    quick_sort(arr, pivote_index + 1, end)
    return arr


arr = [8, 3, 10, 2, 5, 7]
print(quick_sort(arr, 0, len(arr) - 1))


