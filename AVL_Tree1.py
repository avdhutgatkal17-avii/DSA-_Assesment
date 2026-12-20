# AVL TREE - STUDENT MANAGEMENT SYSTEM

class Node:

    def __init__(self, roll, name):

        self.roll = roll
        self.name = name

        self.left = None
        self.right = None

        self.height = 1


class StudentAVL:

    # FIND HEIGHT
    def get_height(self, root):

        if root is None:
            return 0

        return root.height

    # FIND BALANCE FACTOR
    def balance_factor(self, root):

        if root is None:
            return 0

        return (
            self.get_height(root.left)
            - self.get_height(root.right)
        )

    # UPDATE HEIGHT
    def update_height(self, root):

        root.height = 1 + max(
            self.get_height(root.left),
            self.get_height(root.right)
        )

    # RIGHT ROTATION
    def right_rotation(self, y):

        x = y.left
        temp = x.right

        x.right = y
        y.left = temp

        self.update_height(y)
        self.update_height(x)

        return x

    # LEFT ROTATION
    def left_rotation(self, x):

        y = x.right
        temp = y.left

        y.left = x
        x.right = temp

        self.update_height(x)
        self.update_height(y)

        return y

    # INSERT STUDENT
    def insert(self, root, roll, name):

        if root is None:

            return Node(roll, name)

        if roll < root.roll:

            root.left = self.insert(
                root.left, roll, name
            )

        elif roll > root.roll:

            root.right = self.insert(
                root.right, roll, name
            )

        else:

            print("Roll number already exists!")
            return root

        self.update_height(root)

        balance = self.balance_factor(root)

        # LL CASE
        if balance > 1 and roll < root.left.roll:

            return self.right_rotation(root)

        # RR CASE
        if balance < -1 and roll > root.right.roll:

            return self.left_rotation(root)

        # LR CASE
        if balance > 1 and roll > root.left.roll:

            root.left = self.left_rotation(root.left)

            return self.right_rotation(root)

        # RL CASE
        if balance < -1 and roll < root.right.roll:

            root.right = self.right_rotation(root.right)

            return self.left_rotation(root)

        return root

    # SEARCH STUDENT
    def search(self, root, roll):

        if root is None:
            return None

        if root.roll == roll:
            return root

        if roll < root.roll:

            return self.search(root.left, roll)

        return self.search(root.right, roll)

    # FIND MINIMUM NODE
    def minimum(self, root):

        while root.left is not None:

            root = root.left

        return root

    # DELETE STUDENT
    def delete(self, root, roll):

        if root is None:
            return None

        if roll < root.roll:

            root.left = self.delete(root.left, roll)

        elif roll > root.roll:

            root.right = self.delete(root.right, roll)

        else:

            if root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            temp = self.minimum(root.right)

            root.roll = temp.roll
            root.name = temp.name

            root.right = self.delete(
                root.right, temp.roll
            )

        self.update_height(root)

        balance = self.balance_factor(root)

        # LL
        if balance > 1 and self.balance_factor(root.left) >= 0:

            return self.right_rotation(root)

        # LR
        if balance > 1 and self.balance_factor(root.left) < 0:

            root.left = self.left_rotation(root.left)

            return self.right_rotation(root)

        # RR
        if balance < -1 and self.balance_factor(root.right) <= 0:

            return self.left_rotation(root)

        # RL
        if balance < -1 and self.balance_factor(root.right) > 0:

            root.right = self.right_rotation(root.right)

            return self.left_rotation(root)

        return root

    # INORDER
    def inorder(self, root):

        if root:

            self.inorder(root.left)

            print(
                "Roll:", root.roll,
                "Name:", root.name
            )

            self.inorder(root.right)

    # PREORDER
    def preorder(self, root):

        if root:

            print(root.roll, root.name)

            self.preorder(root.left)
            self.preorder(root.right)

    # POSTORDER
    def postorder(self, root):

        if root:

            self.postorder(root.left)
            self.postorder(root.right)

            print(root.roll, root.name)

    # COUNT STUDENTS
    def count(self, root):

        if root is None:
            return 0

        return (
            1
            + self.count(root.left)
            + self.count(root.right)
        )

    # DISPLAY TREE
    def display(self, root, level=0):

        if root:

            self.display(root.right, level + 1)

            print(
                "    " * level,
                root.roll,
                "-",
                root.name
            )

            self.display(root.left, level + 1)


# MAIN PROGRAM

tree = StudentAVL()

root = None

while True:

    print("\n===== STUDENT AVL TREE =====")

    print("1. Insert Student")
    print("2. Delete Student")
    print("3. Search Student")
    print("4. Inorder Traversal")
    print("5. Preorder Traversal")
    print("6. Postorder Traversal")
    print("7. Count Students")
    print("8. Display Height")
    print("9. Display Tree")
    print("10. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        roll = int(input("Enter roll number: "))
        name = input("Enter student name: ")

        root = tree.insert(root, roll, name)

        print("Student inserted successfully!")

    elif choice == 2:

        roll = int(input("Enter roll number: "))

        if tree.search(root, roll):

            root = tree.delete(root, roll)

            print("Student deleted successfully!")

        else:

            print("Student not found!")

    elif choice == 3:

        roll = int(input("Enter roll number: "))

        student = tree.search(root, roll)

        if student:

            print("Student Found!")
            print("Roll Number:", student.roll)
            print("Name:", student.name)

        else:

            print("Student not found!")

    elif choice == 4:

        tree.inorder(root)

    elif choice == 5:

        tree.preorder(root)

    elif choice == 6:

        tree.postorder(root)

    elif choice == 7:

        print("Total students:", tree.count(root))

    elif choice == 8:

        print("Tree height:", tree.get_height(root))

    elif choice == 9:

        tree.display(root)

    elif choice == 10:

        print("Program terminated!")
        break

    else:

        print("Invalid choice!")
