# LINEAR QUEUE IMPLEMENTATION USING ARRAY

class Queue:

    def __init__(self, size):

        self.size = size
        self.queue = [None] * size

        self.front = -1
        self.rear = -1

    # CHECK WHETHER QUEUE IS EMPTY
    def isEmpty(self):

        if self.front == -1:
            return True
        else:
            return False

    # CHECK WHETHER QUEUE IS FULL
    def isFull(self):

        if self.rear == self.size - 1:
            return True
        else:
            return False

    # INSERT ELEMENT INTO QUEUE
    def enqueue(self, data):

        if self.isFull():

            print("Queue Overflow! Queue is full.")

        else:

            if self.front == -1:
                self.front = 0

            self.rear += 1

            self.queue[self.rear] = data

            print(data, "inserted successfully.")

    # DELETE ELEMENT FROM QUEUE
    def dequeue(self):

        if self.isEmpty():

            print("Queue Underflow! Queue is empty.")

        else:

            deleted = self.queue[self.front]

            print("Deleted element:", deleted)

            self.queue[self.front] = None

            if self.front == self.rear:

                self.front = -1
                self.rear = -1

            else:

                self.front += 1

    # DISPLAY FRONT ELEMENT
    def peek(self):

        if self.isEmpty():

            print("Queue is empty.")

        else:

            print("Front element:", self.queue[self.front])

    # DISPLAY ALL ELEMENTS
    def display(self):

        if self.isEmpty():

            print("Queue is empty.")

        else:

            print("Queue elements are:")

            for i in range(self.front, self.rear + 1):

                print(self.queue[i], end=" ")

            print()

    # COUNT TOTAL ELEMENTS
    def count(self):

        if self.isEmpty():

            print("Total elements: 0")

        else:

            total = self.rear - self.front + 1

            print("Total elements:", total)

    # SEARCH AN ELEMENT
    def search(self, value):

        if self.isEmpty():

            print("Queue is empty.")
            return

        for i in range(self.front, self.rear + 1):

            if self.queue[i] == value:

                print("Element found at position:", i - self.front + 1)
                return

        print("Element not found.")

    # UPDATE AN ELEMENT
    def update(self, old, new):

        if self.isEmpty():

            print("Queue is empty.")
            return

        for i in range(self.front, self.rear + 1):

            if self.queue[i] == old:

                self.queue[i] = new

                print("Element updated successfully.")
                return

        print("Element not found.")

    # DISPLAY FRONT AND REAR
    def show_front_rear(self):

        if self.isEmpty():

            print("Queue is empty.")

        else:

            print("Front position:", self.front)
            print("Rear position:", self.rear)

            print("Front element:", self.queue[self.front])
            print("Rear element:", self.queue[self.rear])

    # CLEAR ENTIRE QUEUE
    def clear(self):

        self.queue = [None] * self.size

        self.front = -1
        self.rear = -1

        print("Queue cleared successfully.")


# MAIN PROGRAM

size = int(input("Enter queue size: "))

q = Queue(size)

while True:

    print("\n========== LINEAR QUEUE MENU ==========")

    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. Display")
    print("5. Check Empty")
    print("6. Check Full")
    print("7. Count Elements")
    print("8. Search Element")
    print("9. Update Element")
    print("10. Show Front and Rear")
    print("11. Clear Queue")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        data = int(input("Enter element to insert: "))
        q.enqueue(data)

    elif choice == 2:

        q.dequeue()

    elif choice == 3:

        q.peek()

    elif choice == 4:

        q.display()

    elif choice == 5:

        if q.isEmpty():
            print("Queue is Empty.")
        else:
            print("Queue is Not Empty.")

    elif choice == 6:

        if q.isFull():
            print("Queue is Full.")
        else:
            print("Queue is Not Full.")

    elif choice == 7:

        q.count()

    elif choice == 8:

        value = int(input("Enter element to search: "))
        q.search(value)

    elif choice == 9:

        old = int(input("Enter old element: "))
        new = int(input("Enter new element: "))

        q.update(old, new)

    elif choice == 10:

        q.show_front_rear()

    elif choice == 11:

        q.clear()

    elif choice == 12:

        print("Program terminated successfully.")
        break

    else:

        print("Invalid choice! Please try again.")
