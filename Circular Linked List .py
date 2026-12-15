
# CIRCULAR SINGLY LINKED LIST

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:

    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        new_node.next = self.head
        temp.next = new_node
        self.head = new_node

        print("Node inserted at beginning!")

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

        print("Node inserted at end!")

    # Insert at position
    def insert_position(self, data, position):
        if position < 1:
            print("Invalid position!")
            return

        if position == 1:
            self.insert_beginning(data)
            return

        if self.head is None:
            print("Invalid position!")
            return

        temp = self.head

        for i in range(position - 2):
            temp = temp.next

            if temp == self.head:
                print("Invalid position!")
                return

        new_node = Node(data)
        new_node.next = temp.next
        temp.next = new_node

        print("Node inserted successfully!")

    # Delete beginning
    def delete_beginning(self):
        if self.head is None:
            print("List is empty!")
            return

        if self.head.next == self.head:
            self.head = None
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        self.head = self.head.next
        temp.next = self.head

        print("First node deleted!")

    # Delete end
    def delete_end(self):
        if self.head is None:
            print("List is empty!")
            return

        if self.head.next == self.head:
            self.head = None
            return

        temp = self.head

        while temp.next.next != self.head:
            temp = temp.next

        temp.next = self.head

        print("Last node deleted!")

    # Delete by value
    def delete_value(self, value):
        if self.head is None:
            print("List is empty!")
            return

        if self.head.data == value:
            self.delete_beginning()
            return

        temp = self.head

        while temp.next != self.head:

            if temp.next.data == value:
                temp.next = temp.next.next
                print("Node deleted!")
                return

            temp = temp.next

        print("Value not found!")

    # Display circular list
    def display(self):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head

        print("Circular Linked List:", end=" ")

        while True:
            print(temp.data, end=" -> ")
            temp = temp.next

            if temp == self.head:
                break

        print("(Back to Head)")

    # Search element
    def search(self, value):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head
        position = 1

        while True:
            if temp.data == value:
                print("Element found at position:", position)
                return

            temp = temp.next
            position += 1

            if temp == self.head:
                break

        print("Element not found!")

    # Count nodes
    def count_nodes(self):
        if self.head is None:
            print("Total nodes: 0")
            return

        count = 0
        temp = self.head

        while True:
            count += 1
            temp = temp.next

            if temp == self.head:
                break

        print("Total nodes:", count)

    # Update node
    def update(self, old, new):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head

        while True:
            if temp.data == old:
                temp.data = new
                print("Node updated!")
                return

            temp = temp.next

            if temp == self.head:
                break

        print("Value not found!")

    # Reverse circular linked list
    def reverse(self):
        if self.head is None or self.head.next == self.head:
            print("List cannot be reversed!")
            return

        previous = None
        current = self.head
        old_head = self.head

        while True:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

            if current == old_head:
                break

        old_head.next = previous
        self.head = previous

        print("Circular list reversed!")


# MAIN PROGRAM

cll = CircularLinkedList()

while True:

    print("\n----- CIRCULAR LINKED LIST MENU -----")
    print("1. Insert Beginning")
    print("2. Insert End")
    print("3. Insert Position")
    print("4. Delete Beginning")
    print("5. Delete End")
    print("6. Delete by Value")
    print("7. Display")
    print("8. Search")
    print("9. Count Nodes")
    print("10. Update")
    print("11. Reverse")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        cll.insert_beginning(data)

    elif choice == 2:
        data = int(input("Enter data: "))
        cll.insert_end(data)

    elif choice == 3:
        data = int(input("Enter data: "))
        pos = int(input("Enter position: "))
        cll.insert_position(data, pos)

    elif choice == 4:
        cll.delete_beginning()

    elif choice == 5:
        cll.delete_end()

    elif choice == 6:
        value = int(input("Enter value: "))
        cll.delete_value(value)

    elif choice == 7:
        cll.display()

    elif choice == 8:
        value = int(input("Enter value: "))
        cll.search(value)

    elif choice == 9:
        cll.count_nodes()

    elif choice == 10:
        old = int(input("Enter old value: "))
        new = int(input("Enter new value: "))
        cll.update(old, new)

    elif choice == 11:
        cll.reverse()

    elif choice == 12:
        print("Program terminated!")
        break

    else:
        print("Invalid choice!")
