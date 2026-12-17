
# NODE CREATION

class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


# Creating nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# Connecting nodes
node1.next = node2
node2.next = node3

# Display linked list
temp = node1

while temp is not None:

    print(temp.data, end=" -> ")

    temp = temp.next

print("None")
