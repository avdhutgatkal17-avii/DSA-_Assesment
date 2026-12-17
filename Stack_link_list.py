# STACK IMPLEMENTATION USING LINKED LIST

# NODE CLASS
class Node:

    def __init__(self, data):

        self.data = data
        self.next = None


# STACK CLASS
class Stack:

    def __init__(self):

        self.top = None

    # CHECK STACK EMPTY
    def isEmpty(self):

        return self.top is None

    # PUSH OPERATION
    def push(self, data):

        new_node = Node(data)

        new_node.next = self.top

        self.top = new_node

        print(data, "inserted into stack.")

    # POP OPERATION
    def pop(self):

        if self.isEmpty():

            print("Stack Underflow! Stack is empty.")
            return

        deleted = self.top.data

        self.top = self.top.next

        print("Deleted element:", deleted)

    # PEEK OPERATION
    def peek(self):

        if self.isEmpty():

            print("Stack is empty.")

        else:

            print("Top element:", self.top.data)

    # DISPLAY STACK
    def display(self):

        if self.isEmpty():

            print("Stack is empty.")
            return

        temp = self.top

        print("Stack elements:")

        while temp is not None:

            print(temp.data)

            temp = temp.next

    # SEARCH ELEMENT
    def search(self, value):

        temp = self.top
        position = 1

        while temp is not None:

            if temp.data == value:

                print("Element found at position:", position)
                return

            temp = temp.next
            position += 1

        print("Element not found.")

    # UPDATE ELEMENT
    def update(self, old, new):

        temp = self.top

        while temp is not None:

            if temp.data == old:

                temp.data = new

                print("Element updated successfully.")
                return

            temp = temp.next

        print("Element not found.")

    # COUNT ELEMENTS
    def count(self):

        count = 0
        temp = self.top

        while temp is not None:

            count += 1
            temp = temp.next

        print("Total elements:", count)

    # REVERSE STACK
    def reverse(self):

        previous = None
        current = self.top

        while current is not None:

            next_node = current.next

            current.next = previous

            previous = current

            current = next_node

        self.top = previous

        print("Stack reversed successfully.")

    # CLEAR STACK
    def clear(self):

        self.top = None

        print("Stack cleared successfully.")

    # DISPLAY TOP ELEMENT AND STATUS
    def stack_status(self):

        if self.isEmpty():

            print("Stack is empty.")

        else:

            print("Top element:", self.top.data)
            print("Stack is not empty.")


# MAIN PROGRAM

s = Stack()

while True:

    print("\n========== STACK USING LINKED LIST ==========")

    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Search")
    print("6. Update")
    print("7. Count Elements")
    print("8. Check Empty")
    print("9. Reverse Stack")
    print("10. Clear Stack")
    print("11. Stack Status")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        data = int(input("Enter element: "))
        s.push(data)

    elif choice == 2:

        s.pop()

    elif choice == 3:

        s.peek()

    elif choice == 4:

        s.display()

    elif choice == 5:

        value = int(input("Enter element to search: "))
        s.search(value)

    elif choice == 6:

        old = int(input("Enter old element: "))
        new = int(input("Enter new element: "))

        s.update(old, new)

    elif choice == 7:

        s.count()

    elif choice == 8:

        if s.isEmpty():
            print("Stack is Empty.")
        else:
            print("Stack is Not Empty.")

    elif choice == 9:

        s.reverse()

    elif choice == 10:

        s.clear()

    elif choice == 11:

        s.stack_status()

    elif choice == 12:

        print("Program terminated successfully.")
        break

    else:

        print("Invalid choice! Please try again.")
