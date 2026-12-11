class Graph:
    def __init__(self, vertex):
        self.mat = [[0] * vertex for _ in range(vertex)]
        self.size = vertex

    def add_edge(self, source, destination, type='u', weight=1):

        if not (0 <= source < self.size and
                0 <= destination < self.size):
            print("Invalid vertex!")
            return

        if type == 'u':  # Undirected
            self.mat[source][destination] = 1
            self.mat[destination][source] = 1

        elif type == 'd':  # Directed
            self.mat[source][destination] = 1

        elif type == 'w':  # Directed weighted
            self.mat[source][destination] = weight

        else:
            print("Invalid graph type!")

    def remove_edge(self, source, destination, type='d'):
        if not (0 <= source < self.size and
                0 <= destination < self.size):
            print("Invalid vertex!")
            return

        self.mat[source][destination] = 0

        if type == 'u':
            self.mat[destination][source] = 0

    def print(self):
        for row in self.mat:
            print(" ".join(map(str, row)))

    def DFS(self, source):
        visited = [False] * self.size
        stack = [source]

        while(stack):
            v = stack.pop()

            if visited[v] == False:
                print(v, end=" -> ")
                visited[v] = True

            for i in range(self.size):
                if self.mat[v][i] == 1 and visited[i] == False:
                    stack.append(i)

g = Graph(6)

g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(2, 3)
g.add_edge(2, 4)
g.add_edge(4, 5)
g.add_edge(3, 5)

g.DFS(0)