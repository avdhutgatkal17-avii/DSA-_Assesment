
# STACK IMPLEMENTATION USING ARRAY

class Stack:

    def __init__(self, size):
        self.size = size
        self.stack = []
        self.top = -1

    # Check whether stack is empty
    def isEmpty(self):
        if self.top == -1:
            return True
        else:
            return False

    # Check whether stack is full
    def isFull(self):
        if self.top == self.size - 1:
            return True
        else:
            return False

    # PUSH OPERATION
    def push(self, data):

        if self.isFull():
            print("Stack Overflow! Stack is full.")

        else:
            self.stack.append(data)
            self.top += 1
            print(data, "inserted into stack.")

    # POP OPERATION
    def pop(self):

        if self.isEmpty():
            print("Stack Underflow! Stack is empty.")

        else:
            deleted = self.stack.pop()
            self.top -= 1
            print("Deleted element:", deleted)

    # PEEK OPERATION
    def peek(self):

        if self.isEmpty():
            print("Stack is empty.")

        else:
            print("Top element is:", self.stack[self.top])

    # DISPLAY STACK
    def display(self):

        if self.isEmpty():
            print("Stack is empty.")

        else:
            print("Stack elements are:")

            for i in range(self.top, -1, -1):
                print(self.stack[i])

    # COUNT STACK ELEMENTS
    def count(self):
        print("Total elements:", self.top + 1)

    # SEARCH ELEMENT
    def search(self, value):

        if self.isEmpty():
            print("Stack is empty.")
            return

        for i in range(self.top, -1, -1):

            if self.stack[i] == value:
                print("Element found at position:", self.top - i + 1)
                return

        print("Element not found.")

    # UPDATE ELEMENT
    def update(self, old, new):

        for i in range(self.top, -1, -1):

            if self.stack[i] == old:
                self.stack[i] = new
                print("Element updated successfully.")
                return

        print("Element not found.")

    # DELETE ALL ELEMENTS
    def clear(self):

        self.stack.clear()
        self.top = -1

        print("Stack cleared successfully.")

    # REVERSE STACK
    def reverse(self):

        if self.isEmpty():
            print("Stack is empty.")
            return

        self.stack.reverse()
        print("Stack reversed successfully.")


# MAIN PROGRAM

size = int(input("Enter stack size: "))

s = Stack(size)

while True:

    print("\n========== STACK MENU ==========")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Check Empty")
    print("6. Check Full")
    print("7. Count Elements")
    print("8. Search Element")
    print("9. Update Element")
    print("10. Reverse Stack")
    print("11. Clear Stack")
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

        if s.isEmpty():
            print("Stack is Empty.")
        else:
            print("Stack is Not Empty.")

    elif choice == 6:

        if s.isFull():
            print("Stack is Full.")
        else:
            print("Stack is Not Full.")

    elif choice == 7:

        s.count()

    elif choice == 8:

        value = int(input("Enter element to search: "))
        s.search(value)

    elif choice == 9:

        old = int(input("Enter old element: "))
        new = int(input("Enter new element: "))
        s.update(old, new)

    elif choice == 10:

        s.reverse()

    elif choice == 11:

        s.clear()

    elif choice == 12:

        print("Stack program terminated.")
        break

    else:

        print("Invalid choice! Please try again.")
