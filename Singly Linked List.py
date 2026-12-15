
# SINGLY LINKED LIST

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:

    def __init__(self):
        self.head = None

    # Insert node at beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print("Node inserted at beginning!")

    # Insert node at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        print("Node inserted at end!")

    # Insert at specific position
    def insert_position(self, data, position):
        new_node = Node(data)

        if position == 1:
            new_node.next = self.head
            self.head = new_node
            return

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
        temp.next = new_node
        print("Node inserted successfully!")

    # Delete first node
    def delete_beginning(self):
        if self.head is None:
            print("List is empty!")
            return

        self.head = self.head.next
        print("First node deleted!")

    # Delete last node
    def delete_end(self):
        if self.head is None:
            print("List is empty!")
            return

        if self.head.next is None:
            self.head = None
            return

        temp = self.head

        while temp.next.next:
            temp = temp.next

        temp.next = None
        print("Last node deleted!")

    # Delete node by value
    def delete_value(self, value):
        if self.head is None:
            print("List is empty!")
            return

        if self.head.data == value:
            self.head = self.head.next
            print("Node deleted!")
            return

        temp = self.head

        while temp.next and temp.next.data != value:
            temp = temp.next

        if temp.next is None:
            print("Value not found!")
        else:
            temp.next = temp.next.next
            print("Node deleted successfully!")

    # Display linked list
    def display(self):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head
        print("Linked List:", end=" ")

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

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

    # Count total nodes
    def count_nodes(self):
        count = 0
        temp = self.head

        while temp:
            count += 1
            temp = temp.next

        print("Total nodes:", count)

    # Update node
    def update(self, old_value, new_value):
        temp = self.head

        while temp:
            if temp.data == old_value:
                temp.data = new_value
                print("Node updated!")
                return

            temp = temp.next

        print("Value not found!")

    # Reverse linked list
    def reverse(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous
        print("Linked list reversed!")


# MAIN PROGRAM

sll = SinglyLinkedList()

while True:

    print("\n----- SINGLY LINKED LIST MENU -----")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Position")
    print("4. Delete Beginning")
    print("5. Delete End")
    print("6. Delete by Value")
    print("7. Display")
    print("8. Search")
    print("9. Count Nodes")
    print("10. Update Node")
    print("11. Reverse List")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        sll.insert_beginning(data)

    elif choice == 2:
        data = int(input("Enter data: "))
        sll.insert_end(data)

    elif choice == 3:
        data = int(input("Enter data: "))
        pos = int(input("Enter position: "))
        sll.insert_position(data, pos)

    elif choice == 4:
        sll.delete_beginning()

    elif choice == 5:
        sll.delete_end()

    elif choice == 6:
        value = int(input("Enter value: "))
        sll.delete_value(value)

    elif choice == 7:
        sll.display()

    elif choice == 8:
        value = int(input("Enter value: "))
        sll.search(value)

    elif choice == 9:
        sll.count_nodes()

    elif choice == 10:
        old = int(input("Enter old value: "))
        new = int(input("Enter new value: "))
        sll.update(old, new)

    elif choice == 11:
        sll.reverse()

    elif choice == 12:
        print("Program terminated!")
        break

    else:
        print("Invalid choice!")
