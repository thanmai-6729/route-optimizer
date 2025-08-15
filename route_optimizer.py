import heapq
import csv

# Class to represent a location (e.g., a city) in our map
class Node:
    def __init__(self, name):
        self.name = name
        self.neighbors = []  # This will store all the roads connected to this city

# Class to represent a road connecting two locations
class Edge:
    def __init__(self, source, destination, weight):
        self.source = source
        self.destination = destination
        self.weight = weight  # The distance or time of the road

# Class to represent the entire map itself
class Graph:
    def __init__(self):
        self.nodes = {}  # This will hold all the cities in our map

    def add_node(self, name):
        if name not in self.nodes:
            self.nodes[name] = Node(name)

    def add_edge(self, source_name, destination_name, weight):
        # First, make sure the cities exist on our map
        self.add_node(source_name)
        self.add_node(destination_name)
        
        source_node = self.nodes[source_name]
        destination_node = self.nodes[destination_name]
        
        # Add a road in both directions (e.g., if you can go from A to B, you can also go from B to A)
        source_node.neighbors.append(Edge(source_node, destination_node, weight))
        destination_node.neighbors.append(Edge(destination_node, source_node, weight))

    def load_from_csv(self, file_path):
        with open(file_path, mode='r') as csv_file:
            csv_reader = csv.reader(csv_file)
            for row in csv_reader:
                if len(row) == 3:
                    start, end, weight = row
                    # Convert the weight to a number
                    self.add_edge(start, end, int(weight))

    def find_shortest_path(self, start_name, end_name):
        if start_name not in self.nodes or end_name not in self.nodes:
            return None, None

        distances = {node_name: float('inf') for node_name in self.nodes}
        distances[start_name] = 0
        
        previous_nodes = {}
        priority_queue = [(0, start_name)]
        
        while priority_queue:
            current_distance, current_name = heapq.heappop(priority_queue)
            
            if current_distance > distances[current_name]:
                continue
            
            if current_name == end_name:
                break
            
            current_node = self.nodes[current_name]
            
            for edge in current_node.neighbors:
                neighbor_name = edge.destination.name
                new_distance = current_distance + edge.weight
                
                if new_distance < distances[neighbor_name]:
                    distances[neighbor_name] = new_distance
                    previous_nodes[neighbor_name] = current_name
                    heapq.heappush(priority_queue, (new_distance, neighbor_name))
        
        path = []
        current_node_name = end_name
        while current_node_name in previous_nodes:
            path.insert(0, current_node_name)
            current_node_name = previous_nodes[current_node_name]
        path.insert(0, start_name)

        if distances[end_name] == float('inf'):
            return None, None
        
        return path, distances[end_name]

if __name__ == "__main__":
    delivery_network = Graph()
    delivery_network.load_from_csv('map_data.csv')

    start_point = input("Enter the starting point (e.g., A, B, C): ")
    end_point = input("Enter the ending point (e.g., A, B, C): ")

    shortest_path, total_distance = delivery_network.find_shortest_path(start_point.upper(), end_point.upper())

    if shortest_path:
        print(f"\nShortest path from {start_point.upper()} to {end_point.upper()}:")
        print(" -> ".join(shortest_path))
        print(f"Total distance: {total_distance}")
    else:
        print("\nCould not find a valid path. Please check your start and end locations.")