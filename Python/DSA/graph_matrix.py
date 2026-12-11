class Graph:
    def __init__(self, vertex):
        self.mat = [[0] * vertex for _ in range(vertex)]
        self.size = vertex

    def add_edge(self, source, destination, type, weight=1):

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


print("undirected")

g = Graph(4)

g.add_edge(0, 1, 'u')
g.add_edge(0, 3, 'u')
g.add_edge(1, 2, 'u')

g.print()

print("directed")
n = Graph(4)
n.add_edge(0,1,'d')
n.add_edge(2,1,'d')
n.add_edge(2,3,'d')
n.add_edge(3,1,'d')

n.print()

print("weighted")
j = Graph(4)

j.add_edge(0,3,'w',10)
j.add_edge(1,2,'w',10)
j.add_edge(1,3, 'w', 3)
j.add_edge(2,3,'w',5)
j.print()

print("after removing edge: 0 -> 3")
j.remove_edge(0,3,'w')

j.print()