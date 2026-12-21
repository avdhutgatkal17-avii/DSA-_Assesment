# BFS GRAPH TRAVERSAL

from collections import deque


class Graph:

    def __init__(self):

        self.graph = {}

    # ADD EDGE
    def add_edge(self, u, v):

        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)
        self.graph[v].append(u)

    # DISPLAY GRAPH
    def display(self):

        for vertex in self.graph:

            print(vertex, ":", self.graph[vertex])

    # BFS TRAVERSAL
    def bfs(self, start):

        visited = set()

        queue = deque([start])

        visited.add(start)

        print("BFS Traversal:", end=" ")

        while queue:

            current = queue.popleft()

            print(current, end=" ")

            for neighbour in self.graph[current]:

                if neighbour not in visited:

                    visited.add(neighbour)

                    queue.append(neighbour)

        print()

    # SEARCH NODE
    def search(self, start, target):

        visited = set()

        queue = deque([start])

        visited.add(start)

        while queue:

            current = queue.popleft()

            if current == target:

                print("Element found!")
                return

            for neighbour in self.graph[current]:

                if neighbour not in visited:

                    visited.add(neighbour)

                    queue.append(neighbour)

        print("Element not found!")


# MAIN PROGRAM

g = Graph()

while True:

    print("\n1. Add Edge")
    print("2. Display Graph")
    print("3. BFS Traversal")
    print("4. Search Node")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        u = input("Enter first vertex: ")
        v = input("Enter second vertex: ")

        g.add_edge(u, v)

    elif choice == 2:

        g.display()

    elif choice == 3:

        start = input("Enter starting vertex: ")
        g.bfs(start)

    elif choice == 4:

        start = input("Enter starting vertex: ")
        target = input("Enter target vertex: ")

        g.search(start, target)

    elif choice == 5:

        print("Program ended!")
        break

    else:

        print("Invalid choice!")
