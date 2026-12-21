
# BREADTH FIRST SEARCH (BFS) USING PYTHON

from collections import deque


class Graph:

    def __init__(self):

        # Dictionary to store graph
        self.graph = {}

    # ADD VERTEX
    def add_vertex(self, vertex):

        if vertex not in self.graph:

            self.graph[vertex] = []

            print(vertex, "vertex added successfully.")

        else:

            print("Vertex already exists!")

    # ADD EDGE
    def add_edge(self, v1, v2):

        if v1 not in self.graph:

            self.add_vertex(v1)

        if v2 not in self.graph:

            self.add_vertex(v2)

        # Undirected graph
        if v2 not in self.graph[v1]:

            self.graph[v1].append(v2)

        if v1 not in self.graph[v2]:

            self.graph[v2].append(v1)

        print("Edge added successfully.")

    # DISPLAY GRAPH
    def display_graph(self):

        if not self.graph:

            print("Graph is empty!")
            return

        print("\nGraph Representation:")

        for vertex in self.graph:

            print(vertex, "->", self.graph[vertex])

    # BFS TRAVERSAL
    def bfs(self, start):

        if start not in self.graph:

            print("Starting vertex not found!")
            return

        visited = set()

        queue = deque()

        # Insert starting vertex
        queue.append(start)

        visited.add(start)

        print("BFS Traversal:", end=" ")

        while queue:

            # Remove first element
            current = queue.popleft()

            print(current, end=" ")

            # Visit neighbours
            for neighbour in self.graph[current]:

                if neighbour not in visited:

                    visited.add(neighbour)

                    queue.append(neighbour)

        print()

    # SEARCH VERTEX USING BFS
    def search(self, start, target):

        if start not in self.graph:

            print("Starting vertex not found!")
            return

        visited = set()

        queue = deque()

        queue.append(start)

        visited.add(start)

        while queue:

            current = queue.popleft()

            if current == target:

                print(target, "found in graph!")
                return

            for neighbour in self.graph[current]:

                if neighbour not in visited:

                    visited.add(neighbour)

                    queue.append(neighbour)

        print(target, "not found in reachable graph.")

    # SHORTEST PATH USING BFS
    def shortest_path(self, start, target):

        if start not in self.graph or target not in self.graph:

            print("Invalid starting or destination vertex!")
            return

        queue = deque()

        visited = set()

        parent = {}

        queue.append(start)

        visited.add(start)

        parent[start] = None

        while queue:

            current = queue.popleft()

            if current == target:

                break

            for neighbour in self.graph[current]:

                if neighbour not in visited:

                    visited.add(neighbour)

                    parent[neighbour] = current

                    queue.append(neighbour)

        if target not in parent:

            print("No path found!")
            return

        # Reconstruct shortest path
        path = []

        current = target

        while current is not None:

            path.append(current)

            current = parent[current]

        path.reverse()

        print("Shortest Path:", " -> ".join(path))
        print("Distance:", len(path) - 1)

    # DISPLAY NEIGHBOURS
    def display_neighbours(self, vertex):

        if vertex not in self.graph:

            print("Vertex not found!")
            return

        print(
            "Neighbours of",
            vertex,
            ":",
            self.graph[vertex]
        )

    # COUNT VERTICES
    def count_vertices(self):

        print("Total vertices:", len(self.graph))

    # COUNT EDGES
    def count_edges(self):

        total = 0

        for vertex in self.graph:

            total += len(self.graph[vertex])

        # Divide by 2 for undirected graph
        total = total // 2

        print("Total edges:", total)


# MAIN PROGRAM

g = Graph()

while True:

    print("\n========== BFS GRAPH MENU ==========")

    print("1. Add Vertex")
    print("2. Add Edge")
    print("3. Display Graph")
    print("4. BFS Traversal")
    print("5. Search Vertex")
    print("6. Find Shortest Path")
    print("7. Display Neighbours")
    print("8. Count Vertices")
    print("9. Count Edges")
    print("10. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        vertex = input("Enter vertex: ")

        g.add_vertex(vertex)

    elif choice == 2:

        v1 = input("Enter first vertex: ")

        v2 = input("Enter second vertex: ")

        g.add_edge(v1, v2)

    elif choice == 3:

        g.display_graph()

    elif choice == 4:

        start = input("Enter starting vertex: ")

        g.bfs(start)

    elif choice == 5:

        start = input("Enter starting vertex: ")

        target = input("Enter vertex to search: ")

        g.search(start, target)

    elif choice == 6:

        start = input("Enter starting vertex: ")

        target = input("Enter destination vertex: ")

        g.shortest_path(start, target)

    elif choice == 7:

        vertex = input("Enter vertex: ")

        g.display_neighbours(vertex)

    elif choice == 8:

        g.count_vertices()

    elif choice == 9:

        g.count_edges()

    elif choice == 10:

        print("BFS program terminated!")

        break

    else:

        print("Invalid choice!")
