class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def height(root):
    if root is None:
        return 0
    left_height=height(root.left)
    right_height=height(root.right)
    if left_height>right_height:
        bigger=left_height
    else:
        bigger=right_height
    return 1+bigger
def is_balanced(root):
    if root is None:
        return True
    left_height=height(root.left)
    right_height=height(root.right)
    balance_factor=left_height-right_height
    if balance_factor>1 or balance_factor<-1:
        return False
    if is_balanced(root.left)==False:
        return False
    if is_balanced(root.right)==False:
        return False
    return True
obj=Node(10)
obj.left=Node(5)
obj.right=Node(15)
obj.left.left=Node(2)
obj.left.right=Node(7)
obj.right.left=Node(12)
obj.right.right=Node(20)
print("Height =",height(obj))
if is_balanced(obj):
    print("AVL Tree is Balanced")
else:
    print("AVL Tree is Not Balanced") 