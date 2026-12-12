class Node():
    def __init__(self, value):
        self.data = value
        self.right = None
        self.left = None

def insert(root, value):
    if root is None:
        return Node(value)
    if root.data == value:
        return root
    if root.data > value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root

def search(root, value):
    if root is None:
        print("Data not found")
        return
    if root.data == value:
        print(f"Given {value} Data is found!")
        return
    if root.data > value:
        search(root.left, value)
    else:
        search(root.right, value)

def get_successor(root):
    root = root.right
    while root != None and root.left != None:
        root = root.left
    return root



def delete(root, value):
    if root == None:
        return root
    if root.data > value:
        root.left = delete(root=root.left, value=value)

    elif root.data < value:
        root.right = delete(root.right, value)

    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        else:
            succ = get_successor(root)
            root.data = succ.data
            root.right = delete(root.right, succ.data)

    return root


def in_order(root):
    if root is not None:
        in_order(root.left)
        print(root.data, end=" -> ")
        in_order(root.right)

# root = Node(20)
# root.left = Node(15)
# root.left.left = Node(12)
# root.left.right = Node(18)
# root.right = Node(30)
# root.right.right = Node(40)

# in_order(root)


root = insert(None, 20)
root = insert(root, 15)
root = insert(root, 12)
root = insert(root, 18)
root = insert(root, 30)
root = insert(root, 40)
root = insert(root, 50)

in_order(root)
# search(root, 122)

delete(root, 12)
print()
in_order(root)

delete(root, 40)
print()
in_order(root)

delete(root, 30)
print()
in_order(root)