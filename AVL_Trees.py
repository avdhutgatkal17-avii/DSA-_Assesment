
# AVL TREE IMPLEMENTATION IN PYTHON

# NODE CREATION
class Node:

    def __init__(self, data):

        self.data = data
        self.left = None
        self.right = None
        self.height = 1


# AVL TREE CLASS
class AVLTree:

    # FIND HEIGHT
    def height(self, root):

        if root is None:
            return 0

        return root.height

    # FIND BALANCE FACTOR
    def get_balance(self, root):

        if root is None:
            return 0

        return self.height(root.left) - self.height(root.right)

    # RIGHT ROTATION
    def right_rotate(self, y):

        x = y.left
        T2 = x.right

        # Perform rotation
        x.right = y
        y.left = T2

        # Update heights
        y.height = 1 + max(
            self.height(y.left),
            self.height(y.right)
        )

        x.height = 1 + max(
            self.height(x.left),
            self.height(x.right)
        )

        return x

    # LEFT ROTATION
    def left_rotate(self, x):

        y = x.right
        T2 = y.left

        # Perform rotation
        y.left = x
        x.right = T2

        # Update heights
        x.height = 1 + max(
            self.height(x.left),
            self.height(x.right)
        )

        y.height = 1 + max(
            self.height(y.left),
            self.height(y.right)
        )

        return y

    # INSERT NODE
    def insert(self, root, data):

        # Normal BST insertion
        if root is None:
            return Node(data)

        if data < root.data:

            root.left = self.insert(root.left, data)

        elif data > root.data:

            root.right = self.insert(root.right, data)

        else:

            print("Duplicate values are not allowed.")
            return root

        # Update height
        root.height = 1 + max(
            self.height(root.left),
            self.height(root.right)
        )

        # Calculate balance factor
        balance = self.get_balance(root)

        # CASE 1: LEFT LEFT
        if balance > 1 and data < root.left.data:

            return self.right_rotate(root)

        # CASE 2: RIGHT RIGHT
        if balance < -1 and data > root.right.data:

            return self.left_rotate(root)

        # CASE 3: LEFT RIGHT
        if balance > 1 and data > root.left.data:

            root.left = self.left_rotate(root.left)

            return self.right_rotate(root)

        # CASE 4: RIGHT LEFT
        if balance < -1 and data < root.right.data:

            root.right = self.right_rotate(root.right)

            return self.left_rotate(root)

        return root

    # FIND MINIMUM NODE
    def min_value_node(self, root):

        current = root

        while current.left is not None:

            current = current.left

        return current

    # DELETE NODE
    def delete(self, root, data):

        if root is None:
            return root

        # Search node
        if data < root.data:

            root.left = self.delete(root.left, data)

        elif data > root.data:

            root.right = self.delete(root.right, data)

        else:

            # Node has no left child
            if root.left is None:

                return root.right

            # Node has no right child
            elif root.right is None:

                return root.left

            # Node has two children
            temp = self.min_value_node(root.right)

            root.data = temp.data

            root.right = self.delete(
                root.right,
                temp.data
            )

        # Update height
        root.height = 1 + max(
            self.height(root.left),
            self.height(root.right)
        )

        # Calculate balance
        balance = self.get_balance(root)

        # LEFT LEFT CASE
        if balance > 1 and self.get_balance(root.left) >= 0:

            return self.right_rotate(root)

        # LEFT RIGHT CASE
        if balance > 1 and self.get_balance(root.left) < 0:

            root.left = self.left_rotate(root.left)

            return self.right_rotate(root)

        # RIGHT RIGHT CASE
        if balance < -1 and self.get_balance(root.right) <= 0:

            return self.left_rotate(root)

        # RIGHT LEFT CASE
        if balance < -1 and self.get_balance(root.right) > 0:

            root.right = self.right_rotate(root.right)

            return self.left_rotate(root)

        return root

    # SEARCH NODE
    def search(self, root, data):

        if root is None:
            return False

        if root.data == data:
            return True

        if data < root.data:

            return self.search(root.left, data)

        return self.search(root.right, data)

    # INORDER TRAVERSAL
    def inorder(self, root):

        if root:

            self.inorder(root.left)

            print(root.data, end=" ")

            self.inorder(root.right)

    # PREORDER TRAVERSAL
    def preorder(self, root):

        if root:

            print(root.data, end=" ")

            self.preorder(root.left)

            self.preorder(root.right)

    # POSTORDER TRAVERSAL
    def postorder(self, root):

        if root:

            self.postorder(root.left)

            self.postorder(root.right)

            print(root.data, end=" ")

    # COUNT TOTAL NODES
    def count_nodes(self, root):

        if root is None:
            return 0

        return (
            1
            + self.count_nodes(root.left)
            + self.count_nodes(root.right)
        )

    # DISPLAY TREE STRUCTURE
    def display(self, root, level=0, prefix="Root:"):

        if root is not None:

            print(" " * (level * 4), prefix, root.data)

            self.display(root.left, level + 1, "L---")

            self.display(root.right, level + 1, "R---")


# MAIN PROGRAM
avl = AVLTree()

root = None

while True:

    print("\n========== AVL TREE MENU ==========")

    print("1. Insert Node")
    print("2. Delete Node")
    print("3. Search Node")
    print("4. Inorder Traversal")
    print("5. Preorder Traversal")
    print("6. Postorder Traversal")
    print("7. Find Height")
    print("8. Find Balance Factor")
    print("9. Display Tree")
    print("10. Count Nodes")
    print("11. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        data = int(input("Enter value: "))

        root = avl.insert(root, data)

        print("Node inserted successfully.")

    elif choice == 2:

        data = int(input("Enter value to delete: "))

        if avl.search(root, data):

            root = avl.delete(root, data)

            print("Node deleted successfully.")

        else:

            print("Node not found.")

    elif choice == 3:

        data = int(input("Enter value to search: "))

        if avl.search(root, data):

            print("Element found!")

        else:

            print("Element not found!")

    elif choice == 4:

        print("Inorder Traversal:")

        avl.inorder(root)

        print()

    elif choice == 5:

        print("Preorder Traversal:")

        avl.preorder(root)

        print()

    elif choice == 6:

        print("Postorder Traversal:")

        avl.postorder(root)

        print()

    elif choice == 7:

        print("Tree Height:", avl.height(root))

    elif choice == 8:

        data = int(input("Enter node value: "))

        temp = root

        while temp is not None and temp.data != data:

            if data < temp.data:
                temp = temp.left
            else:
                temp = temp.right

        if temp is not None:

            print(
                "Balance Factor:",
                avl.get_balance(temp)
            )

        else:

            print("Node not found.")

    elif choice == 9:

        print("AVL Tree Structure:")

        avl.display(root)

    elif choice == 10:

        print(
            "Total Nodes:",
            avl.count_nodes(root)
        )

    elif choice == 11:

        print("Program terminated.")

        break

    else:

        print("Invalid choice!")
