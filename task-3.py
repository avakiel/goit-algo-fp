import heapq


class Graph:
    def __init__(self):
        self.vertices = {}
    
    def add_vertex(self, vertex):
        if vertex not in self.vertices:
            self.vertices[vertex] = []
    
    def add_edge(self, from_vertex, to_vertex, weight):
        if weight < 0:
            raise ValueError("Dijkstra's algorithm requires non-negative edge weights")
        if from_vertex not in self.vertices:
            self.add_vertex(from_vertex)
        if to_vertex not in self.vertices:
            self.add_vertex(to_vertex)
        self.vertices[from_vertex].append((to_vertex, weight))
    
    def add_undirected_edge(self, vertex1, vertex2, weight):
        self.add_edge(vertex1, vertex2, weight)
        self.add_edge(vertex2, vertex1, weight)
    
    def get_neighbors(self, vertex):
        return self.vertices.get(vertex, [])


def dijkstra(graph, start):
    distances = {vertex: float('inf') for vertex in graph.vertices}
    distances[start] = 0
    previous = {vertex: None for vertex in graph.vertices}
    
    heap = [(0, start)]
    visited = set()
    
    while heap:
        current_distance, current_vertex = heapq.heappop(heap)
        
        if current_vertex in visited:
            continue
        
        visited.add(current_vertex)
        
        for neighbor, weight in graph.get_neighbors(current_vertex):
            if neighbor in visited:
                continue
            
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(heap, (distance, neighbor))
    
    return distances, previous


def get_shortest_path(previous, start, end):
    path = []
    current = end
    
    if previous[current] is None and current != start:
        return None
    
    while current is not None:
        path.append(current)
        current = previous[current]
    
    path.reverse()
    return path if path[0] == start else None


if __name__ == "__main__":
    graph = Graph()
    
    graph.add_edge('A', 'B', 4)
    graph.add_edge('A', 'C', 2)
    graph.add_edge('B', 'C', 1)
    graph.add_edge('B', 'D', 5)
    graph.add_edge('C', 'D', 8)
    graph.add_edge('C', 'E', 10)
    graph.add_edge('D', 'E', 2)
    graph.add_edge('D', 'F', 6)
    graph.add_edge('E', 'F', 3)
    
    start_vertex = 'A'
    distances, previous = dijkstra(graph, start_vertex)
    
    print(f"Shortest distances from vertex '{start_vertex}':")
    for vertex in sorted(distances.keys()):
        dist = distances[vertex]
        if dist == float('inf'):
            print(f"  {vertex}: unreachable")
        else:
            path = get_shortest_path(previous, start_vertex, vertex)
            path_str = " -> ".join(path)
            print(f"  {vertex}: {dist} (path: {path_str})")

