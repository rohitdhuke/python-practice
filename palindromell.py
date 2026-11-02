def isPalindrome(head):
    arr = []
    current = head

    # Traverse and store node data
    while current is not None:
        arr.append(current.data)
        current = current.next
    arr1=arr[::-1]

    # Compare original and reversed array
    if arr==arr1:
        return True
    else:
        return False