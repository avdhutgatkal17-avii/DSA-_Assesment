
# QUEUE IMPLEMENTATION USING CIRCULAR ARRAY

class Queue:

    def __init__(self, size):

        self.size = size
        self.queue = [None] * size

        self.front = -1
        self.rear = -1

    # CHECK QUEUE EMPTY
    def isEmpty(self):

        if self.front == -1:
            return True
        else:
            return False

    # CHECK QUEUE FULL
    def isFull(self):

        if (self.rear + 1) % self.size == self.front:
            return True
        else:
            return False

    # ENQUEUE OPERATION
    def enqueue(self, data):

        if self.isFull():

            print("Queue Overflow! Queue is full.")

        else:

            if self.front == -1:
                self.front = 0

            self.rear = (self.rear + 1) % self.size

            self.queue[self.rear] = data

            print(data, "inserted into queue.")

    # DEQUEUE OPERATION
    def dequeue(self):

        if self.isEmpty():

            print("Queue Underflow! Queue is empty.")

        else:

            deleted = self.queue[self.front]

            self.queue[self.front] = None

            if self.front == self.rear:

                self.front = -1
                self.rear = -1

            else:

                self.front = (self.front + 1) % self.size

            print("Deleted element:", deleted)

    # PEEK OPERATION
    def peek(self):

        if self.isEmpty():

            print("Queue is empty.")

        else:

            print("Front element:", self.queue[self.front])

    # DISPLAY QUEUE
    def display(self):

        if self.isEmpty():

            print("Queue is empty.")
            return

        print("Queue elements:", end=" ")

        i = self.front

        while True:

            print(self.queue[i], end=" ")

            if i == self.rear:
                break

            i = (i + 1) % self.size

        print()

    # COUNT ELEMENTS
    def count(self):

        if self.isEmpty():

            print("Total elements: 0")

        else:

            if self.rear >= self.front:

                total = self.rear - self.front + 1

            else:

                total = self.size - self.front + self.rear + 1

            print("Total elements:", total)

    # SEARCH ELEMENT
    def search(self, value):

        if self.isEmpty():

            print("Queue is empty.")
            return

        i = self.front
        position = 1

        while True:

            if self.queue[i] == value:

                print("Element found at position:", position)
                return

            if i == self.rear:
                break

            i = (i + 1) % self.size
            position += 1

        print("Element not found.")

    # UPDATE ELEMENT
    def update(self, old, new):

        if self.isEmpty():

            print("Queue is empty.")
            return

        i = self.front

        while True:

            if self.queue[i] == old:

                self.queue[i] = new

                print("Element updated successfully.")
                return

            if i == self.rear:
                break

            i = (i + 1) % self.size

        print("Element not found.")

    # CLEAR QUEUE
    def clear(self):

        self.queue = [None] * self.size

        self.front = -1
        self.rear = -1

        print("Queue cleared successfully.")

    # DISPLAY FRONT AND REAR
    def show_front_rear(self):

        if self.isEmpty():

            print("Queue is empty.")

        else:

            print("Front index:", self.front)
            print("Rear index:", self.rear)

            print("Front element:", self.queue[self.front])
            print("Rear element:", self.queue[self.rear])


# MAIN PROGRAM

size = int(input("Enter queue size: "))

q = Queue(size)

while True:

    print("\n========== QUEUE MENU ==========")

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

        data = int(input("Enter element: "))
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

        print("Queue program terminated.")
        break

    else:

        print("Invalid choice! Please try again.")
