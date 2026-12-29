# Singly Linked List

# Creating a Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Creating Linked List
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at Beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at End
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    # Delete a Node
    def delete(self, data):
        temp = self.head

        if temp is not None and temp.data == data:
            self.head = temp.next
            return

        while temp is not None and temp.next is not None:
            if temp.next.data == data:
                temp.next = temp.next.next
                return

            temp = temp.next

        print("Element not found")

    # Display Linked List
    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Main Program
ll = LinkedList()

ll.insert_beginning(10)
ll.insert_beginning(20)
ll.insert_end(30)
ll.insert_end(40)

print("Linked List:")
ll.display()

ll.delete(30)

print("After Deletion:")
ll.display()
