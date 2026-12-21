# DFS (Depth First Search) using Python

class Graph:

    def __init__(self):
        self.graph = {}

    # Add an edge between two vertices
    def add_edge(self, u, v):

        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)
        self.graph[v].append(u)

    # Display graph
    def display(self):

        if not self.graph:
            print("Graph is empty!")
            return

        for vertex in self.graph:
            print(vertex, "->", self.graph[vertex])

    # DFS traversal
    def dfs(self, start):

        if start not in self.graph:
            print("Starting vertex not found!")
            return

        visited = set()

        print("DFS Traversal:")

        self.dfs_recursive(start, visited)

        print()

    # Recursive DFS function
    def dfs_recursive(self, vertex, visited):

        # Mark current vertex as visited
        visited.add(vertex)

        # Print current vertex
        print(vertex, end=" ")

        # Visit all unvisited neighbours
        for neighbour in self.graph[vertex]:

            if neighbour not in visited:
                self.dfs_recursive(neighbour, visited)


# Main program
g = Graph()

while True:

    print("\n----- DFS GRAPH MENU -----")
    print("1. Add Edge")
    print("2. Display Graph")
    print("3. Perform DFS")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        u = input("Enter first vertex: ")
        v = input("Enter second vertex: ")

        g.add_edge(u, v)

        print("Edge added successfully!")

    elif choice == 2:

        g.display()

    elif choice == 3:

        start = input("Enter starting vertex: ")

        g.dfs(start)

    elif choice == 4:

        print("Program terminated!")
        break

    else:

        print("Invalid choice! Try again.")
