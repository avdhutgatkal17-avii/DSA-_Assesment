
# DOUBLY LINKED LIST

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:

    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)

        if self.head is not None:
            new_node.next = self.head
            self.head.prev = new_node

        self.head = new_node
        print("Node inserted at beginning!")

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

        print("Node inserted at end!")

    # Insert at position
    def insert_position(self, data, position):
        if position < 1:
            print("Invalid position!")
            return

        if position == 1:
            self.insert_beginning(data)
            return

        new_node = Node(data)
        temp = self.head

        for i in range(position - 2):
            if temp is None:
                print("Invalid position!")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position!")
            return

        new_node.next = temp.next
        new_node.prev = temp

        if temp.next:
            temp.next.prev = new_node

        temp.next = new_node
        print("Node inserted successfully!")

    # Delete beginning
    def delete_beginning(self):
        if self.head is None:
            print("List is empty!")
            return

        self.head = self.head.next

        if self.head:
            self.head.prev = None

        print("First node deleted!")

    # Delete end
    def delete_end(self):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head

        if temp.next is None:
            self.head = None
            return

        while temp.next:
            temp = temp.next

        temp.prev.next = None
        print("Last node deleted!")

    # Delete by value
    def delete_value(self, value):
        temp = self.head

        while temp:
            if temp.data == value:

                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next

                if temp.next:
                    temp.next.prev = temp.prev

                print("Node deleted!")
                return

            temp = temp.next

        print("Value not found!")

    # Display forward
    def display_forward(self):
        temp = self.head

        print("Forward:", end=" ")

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")

    # Display backward
    def display_backward(self):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        print("Backward:", end=" ")

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.prev

        print("None")

    # Search element
    def search(self, value):
        temp = self.head
        position = 1

        while temp:
            if temp.data == value:
                print("Element found at position:", position)
                return

            temp = temp.next
            position += 1

        print("Element not found!")

    # Count nodes
    def count_nodes(self):
        count = 0
        temp = self.head

        while temp:
            count += 1
            temp = temp.next

        print("Total nodes:", count)

    # Update node
    def update(self, old, new):
        temp = self.head

        while temp:
            if temp.data == old:
                temp.data = new
                print("Node updated!")
                return

            temp = temp.next

        print("Value not found!")

    # Reverse list
    def reverse(self):
        temp = self.head
        previous = None

        while temp:
            next_node = temp.next

            temp.next = previous
            temp.prev = next_node

            previous = temp
            temp = next_node

        self.head = previous
        print("List reversed!")


# MAIN PROGRAM

dll = DoublyLinkedList()

while True:

    print("\n----- DOUBLY LINKED LIST MENU -----")
    print("1. Insert Beginning")
    print("2. Insert End")
    print("3. Insert Position")
    print("4. Delete Beginning")
    print("5. Delete End")
    print("6. Delete by Value")
    print("7. Display Forward")
    print("8. Display Backward")
    print("9. Search")
    print("10. Count Nodes")
    print("11. Update")
    print("12. Reverse")
    print("13. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        dll.insert_beginning(data)

    elif choice == 2:
        data = int(input("Enter data: "))
        dll.insert_end(data)

    elif choice == 3:
        data = int(input("Enter data: "))
        pos = int(input("Enter position: "))
        dll.insert_position(data, pos)

    elif choice == 4:
        dll.delete_beginning()

    elif choice == 5:
        dll.delete_end()

    elif choice == 6:
        value = int(input("Enter value: "))
        dll.delete_value(value)

    elif choice == 7:
        dll.display_forward()

    elif choice == 8:
        dll.display_backward()

    elif choice == 9:
        value = int(input("Enter value: "))
        dll.search(value)

    elif choice == 10:
        dll.count_nodes()

    elif choice == 11:
        old = int(input("Enter old value: "))
        new = int(input("Enter new value: "))
        dll.update(old, new)

    elif choice == 12:
        dll.reverse()

    elif choice == 13:
        print("Program terminated!")
        break

    else:
        print("Invalid choice!")
