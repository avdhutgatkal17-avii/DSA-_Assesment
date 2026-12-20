# AVL TREE - EMPLOYEE MANAGEMENT SYSTEM

class Node:

    def __init__(self, emp_id, salary):

        self.emp_id = emp_id
        self.salary = salary

        self.left = None
        self.right = None

        self.height = 1


class EmployeeAVL:

    # HEIGHT FUNCTION
    def height(self, root):

        if root is None:
            return 0

        return root.height

    # BALANCE FACTOR
    def get_balance(self, root):

        if root is None:
            return 0

        return (
            self.height(root.left)
            - self.height(root.right)
        )

    # UPDATE HEIGHT
    def update_height(self, root):

        root.height = 1 + max(
            self.height(root.left),
            self.height(root.right)
        )

    # RIGHT ROTATION
    def rotate_right(self, y):

        x = y.left
        temp = x.right

        x.right = y
        y.left = temp

        self.update_height(y)
        self.update_height(x)

        return x

    # LEFT ROTATION
    def rotate_left(self, x):

        y = x.right
        temp = y.left

        y.left = x
        x.right = temp

        self.update_height(x)
        self.update_height(y)

        return y

    # INSERT EMPLOYEE
    def insert(self, root, emp_id, salary):

        if root is None:

            return Node(emp_id, salary)

        if emp_id < root.emp_id:

            root.left = self.insert(
                root.left, emp_id, salary
            )

        elif emp_id > root.emp_id:

            root.right = self.insert(
                root.right, emp_id, salary
            )

        else:

            print("Employee ID already exists!")
            return root

        self.update_height(root)

        balance = self.get_balance(root)

        # LEFT LEFT
        if balance > 1 and emp_id < root.left.emp_id:

            return self.rotate_right(root)

        # RIGHT RIGHT
        if balance < -1 and emp_id > root.right.emp_id:

            return self.rotate_left(root)

        # LEFT RIGHT
        if balance > 1 and emp_id > root.left.emp_id:

            root.left = self.rotate_left(root.left)

            return self.rotate_right(root)

        # RIGHT LEFT
        if balance < -1 and emp_id < root.right.emp_id:

            root.right = self.rotate_right(root.right)

            return self.rotate_left(root)

        return root

    # SEARCH EMPLOYEE
    def search(self, root, emp_id):

        if root is None:
            return None

        if root.emp_id == emp_id:
            return root

        if emp_id < root.emp_id:

            return self.search(root.left, emp_id)

        return self.search(root.right, emp_id)

    # UPDATE SALARY
    def update_salary(self, root, emp_id, salary):

        employee = self.search(root, emp_id)

        if employee is None:

            print("Employee not found!")

        else:

            employee.salary = salary

            print("Salary updated successfully!")

    # FIND MINIMUM EMPLOYEE
    def minimum(self, root):

        if root is None:
            return None

        while root.left is not None:

            root = root.left

        return root

    # FIND MAXIMUM EMPLOYEE
    def maximum(self, root):

        if root is None:
            return None

        while root.right is not None:

            root = root.right

        return root

    # DELETE EMPLOYEE
    def delete(self, root, emp_id):

        if root is None:
            return None

        if emp_id < root.emp_id:

            root.left = self.delete(root.left, emp_id)

        elif emp_id > root.emp_id:

            root.right = self.delete(root.right, emp_id)

        else:

            if root.left is None:
                return root.right

            if root.right is None:
                return root.left

            temp = self.minimum(root.right)

            root.emp_id = temp.emp_id
            root.salary = temp.salary

            root.right = self.delete(
                root.right, temp.emp_id
            )

        self.update_height(root)

        balance = self.get_balance(root)

        # LEFT LEFT
        if balance > 1 and self.get_balance(root.left) >= 0:

            return self.rotate_right(root)

        # LEFT RIGHT
        if balance > 1 and self.get_balance(root.left) < 0:

            root.left = self.rotate_left(root.left)

            return self.rotate_right(root)

        # RIGHT RIGHT
        if balance < -1 and self.get_balance(root.right) <= 0:

            return self.rotate_left(root)

        # RIGHT LEFT
        if balance < -1 and self.get_balance(root.right) > 0:

            root.right = self.rotate_right(root.right)

            return self.rotate_left(root)

        return root

    # DISPLAY EMPLOYEES
    def display(self, root):

        if root:

            self.display(root.left)

            print(
                "Employee ID:",
                root.emp_id,
                "| Salary:",
                root.salary
            )

            self.display(root.right)

    # COUNT EMPLOYEES
    def count(self, root):

        if root is None:
            return 0

        return (
            1
            + self.count(root.left)
            + self.count(root.right)
        )

    # TOTAL SALARY
    def total_salary(self, root):

        if root is None:
            return 0

        return (
            root.salary
            + self.total_salary(root.left)
            + self.total_salary(root.right)
        )

    # DISPLAY TREE STRUCTURE
    def show_tree(self, root, level=0):

        if root:

            self.show_tree(root.right, level + 1)

            print(
                "    " * level,
                root.emp_id,
                "Salary:",
                root.salary
            )

            self.show_tree(root.left, level + 1)


# MAIN PROGRAM

tree = EmployeeAVL()

root = None

while True:

    print("\n===== EMPLOYEE AVL TREE =====")

    print("1. Insert Employee")
    print("2. Delete Employee")
    print("3. Search Employee")
    print("4. Update Salary")
    print("5. Display Employees")
    print("6. Find Minimum Employee ID")
    print("7. Find Maximum Employee ID")
    print("8. Count Employees")
    print("9. Calculate Total Salary")
    print("10. Display Tree Height")
    print("11. Show Tree Structure")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        emp_id = int(input("Enter Employee ID: "))
        salary = float(input("Enter Salary: "))

        root = tree.insert(root, emp_id, salary)

        print("Employee inserted!")

    elif choice == 2:

        emp_id = int(input("Enter Employee ID: "))

        if tree.search(root, emp_id):

            root = tree.delete(root, emp_id)

            print("Employee deleted!")

        else:

            print("Employee not found!")

    elif choice == 3:

        emp_id = int(input("Enter Employee ID: "))

        employee = tree.search(root, emp_id)

        if employee:

            print("Employee Found!")
            print("ID:", employee.emp_id)
            print("Salary:", employee.salary)

        else:

            print("Employee not found!")

    elif choice == 4:

        emp_id = int(input("Enter Employee ID: "))
        salary = float(input("Enter new salary: "))

        tree.update_salary(root, emp_id, salary)

    elif choice == 5:

        print("\nEmployee Records:")

        tree.display(root)

    elif choice == 6:

        employee = tree.minimum(root)

        if employee:

            print("Minimum Employee ID:", employee.emp_id)

        else:

            print("Tree is empty!")

    elif choice == 7:

        employee = tree.maximum(root)

        if employee:

            print("Maximum Employee ID:", employee.emp_id)

        else:

            print("Tree is empty!")

    elif choice == 8:

        print("Total Employees:", tree.count(root))

    elif choice == 9:

        print("Total Salary:", tree.total_salary(root))

    elif choice == 10:

        print("Tree Height:", tree.height(root))

    elif choice == 11:

        tree.show_tree(root)

    elif choice == 12:

        print("Program terminated!")
        break

    else:

        print("Invalid choice!")
