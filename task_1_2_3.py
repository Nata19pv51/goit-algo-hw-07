class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

    def __str__(self, level=0, prefix="Root: "):
        ret = "\t" * level + prefix + str(self.val) + "\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

def search(root, key):
    if root is None or root.val == key:
        return root
    if key < root.val:
        return search(root.left, key)
    return search(root.right, key)

def min_value_node(root):
    current = root
    while current.left:
        current = current.left
    return current

def max_value_node(root):
    current = root
    while current.right:
        current = current.right
    return current

def sum_values(root):
    if root is None:
        return 0
        
    left = sum_values(root.left)
    right = sum_values(root.right)
    
    return left + root.val + right


# print("Hello!")
root = Node(5)
root = insert(root, 3)
root = insert(root, 2)
root = insert(root, 4)
root = insert(root, 7)
root = insert(root, 6)
root = insert(root, 8)

min_val = min_value_node(root)
max_val = max_value_node(root)
print(min_val)
print(max_val)

sum_val = sum_values(root)
print(sum_val)
print(root)
