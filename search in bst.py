def searchInBST(root, k):
    #############################
    # PLEASE ADD YOUR CODE HERE #
    #############################
    if root==None:
        return False
    if root.data==k:
        return True
    if root.data >k:
        return searchInBST(root.left,k)
    else:
        return searchInBST(root.right,k)