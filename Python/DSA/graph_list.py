class Graph():
    def __init__(self):
        self.adj_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, source, destination):
        self.add_vertex(source)
        self.add_vertex(destination)

        self.adj_list[source].append(destination)
        self.adj_list[destination].append(source)

    def print(self):
        for vertex in self.adj_list:
            print(vertex, " -> ", self.adj_list[vertex])


g = Graph()

g.add_edge(1,2)
g.add_edge(1,4)
g.add_edge(2,4)
g.add_edge(4,3)
g.add_edge(3,5)
g.add_edge(5,4)

g.print()