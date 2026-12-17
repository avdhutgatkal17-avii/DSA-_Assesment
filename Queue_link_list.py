
# QUEUE IMPLEMENTATION USING LINKED LIST

class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:

    def __init__(self):
        self.front = None
        self.rear = None

    # CHECK WHETHER QUEUE IS EMPTY
    def isEmpty(self):

        return self.front is None

    # ENQUEUE - INSERT ELEMENT
    def enqueue(self, data):

        new_node = Node(data)

        if self.rear is None:

            self.front = new_node
            self.rear = new_node

        else:

            self.rear.next = new_node
            self.rear = new_node

        print(data, "inserted into queue.")

    # DEQUEUE - DELETE ELEMENT
    def dequeue(self):

        if self.isEmpty():

            print("Queue Underflow!")
            return

        deleted = self.front.data

        self.front = self.front.next

        if self.front is None:
            self.rear = None

        print("Deleted element:", deleted)

    # PEEK - DISPLAY FRONT ELEMENT
    def peek(self):

        if self.isEmpty():

            print("Queue is empty.")

        else:

            print("Front element:", self.front.data)

    # DISPLAY QUEUE
    def display(self):

        if self.isEmpty():

            print("Queue is empty.")
            return

        temp = self.front

        print("Queue elements:", end=" ")

        while temp is not None:

            print(temp.data, end=" -> ")

            temp = temp.next

        print("None")

    # COUNT TOTAL NODES
    def count(self):

        count = 0
        temp = self.front

        while temp is not None:

            count += 1
            temp = temp.next

        print("Total elements:", count)

    # SEARCH ELEMENT
    def search(self, value):

        temp = self.front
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

        temp = self.front

        while temp is not None:

            if temp.data == old:

                temp.data = new

                print("Element updated successfully.")
                return

            temp = temp.next

        print("Element not found.")

    # DELETE ALL ELEMENTS
    def clear(self):

        self.front = None
        self.rear = None

        print("Queue cleared successfully.")

    # DISPLAY FRONT AND REAR
    def show_front_rear(self):

        if self.isEmpty():

            print("Queue is empty.")

        else:

            print("Front element:", self.front.data)
            print("Rear element:", self.rear.data)


# MAIN PROGRAM

q = Queue()

while True:

    print("\n========== QUEUE USING LINKED LIST ==========")

    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. Display")
    print("5. Count Elements")
    print("6. Search Element")
    print("7. Update Element")
    print("8. Check Empty")
    print("9. Show Front and Rear")
    print("10. Clear Queue")
    print("11. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        data = int(input("Enter element: "))
        q.enqueue(data)

    elif choice == 2:

        q.dequeue()

    elif choice == 3:

        q.peek()

    elif choice == 4:

        q.display()

    elif choice == 5:

        q.count()

    elif choice == 6:

        value = int(input("Enter element to search: "))
        q.search(value)

    elif choice == 7:

        old = int(input("Enter old element: "))
        new = int(input("Enter new element: "))

        q.update(old, new)

    elif choice == 8:

        if q.isEmpty():
            print("Queue is Empty.")
        else:
            print("Queue is Not Empty.")

    elif choice == 9:

        q.show_front_rear()

    elif choice == 10:

        q.clear()

    elif choice == 11:

        print("Program terminated.")
        break

    else:

        print("Invalid choice!")
