import numpy as np

with open(r'2026/2026-06-Obscured_Airfield/2026-06-Obscured_Airfield.txt') as f:
    lines = [(int(line.split("-")[0]), [int(n) for n in line.split("-")[1].split(",")]) for line in f.read().splitlines()]

class Graph:
    def __init__(self, connections):
        self.graph = self.make_graph(connections)
        self.corners = [node for node, neighbors in self.graph.items() if len(neighbors) == 2]


    def make_graph(self, connections):
        graph = {}
        for node, neighbors in connections:
            graph.setdefault(node, []).extend(neighbors)
            for neighbor in neighbors:
                graph.setdefault(neighbor, []).append(node)
        return graph

    def make_matrix(self):
        start = self.corners[0]

        queue = [(start, (0, 0))]
        visited = set()
        positions = {}
        

        # first lay down the border
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # right, down, left, up
        dirnow = directions[0]
        while queue:
            current, (x, y) = queue.pop(0)
            visited.add(current)
            positions[current] = (x, y)
            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    # corner node
                    if len(self.graph[neighbor]) == 2:
                        queue.append((neighbor, (x + dirnow[0], y + dirnow[1])))
                        dirnow = directions[(directions.index(dirnow) + 1) % 4]  # turn right for corner nodes
                        
                    # border node 
                    if len(self.graph[neighbor]) == 3:
                        queue.append((neighbor, (x + dirnow[0], y + dirnow[1])))
                        break # stop processing other neighbors for border nodes because first node has two not visited neighbors

        
        # determine matrix size
        xs = [x for x, y in positions.values()]
        ys = [y for x, y in positions.values()]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        width = max_x - min_x + 1
        height = max_y - min_y + 1

        matrix = np.zeros((height, width), dtype=int)
        for node, (x, y) in positions.items():
            matrix[y - min_y, x - min_x] = node

        # fill in the rest of the matrix with
        for y in range(1, height - 1):
            for x in range(1, width - 1):
                neighbors_exist = []
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nx, ny = x + dx, y + dy
                    value = matrix[ny, nx]
                    if 0 <= nx < width and 0 <= ny < height and value != 0:
                        neighbors_exist.append(value)
                for node, neighbors in self.graph.items():
                    if node not in visited:      
                        # check if exsisting neigbours is subset of the node's neighbors
                        if set(neighbors_exist).issubset(set(neighbors)):
                            matrix[y, x] = node
                            visited.add(node)
                            break  # stop checking other nodes once a match is found

        return matrix, positions
            
            

        

            
            
        

network = Graph(lines)
matrix, positions = network.make_matrix()
print("Part 1:")
print("\tMatrix shape:", matrix.shape)
middle_x = matrix.shape[1] // 2
middle_y = matrix.shape[0] // 2
print("ID on the middle position:", matrix[middle_y, middle_x])


import numpy as np

def find_transformation(matrix, known_positions):
    for rotation in range(4):
        rotated = np.rot90(matrix, rotation)

        for flip in [False, True]:
            transformed = np.fliplr(rotated) if flip else rotated

            translations = []

            for light_id, (target_x, target_y) in known_positions.items():
                positions = np.argwhere(transformed == light_id)

                row, col = positions[0]
                dx = target_x - col
                dy = target_y - row

                translations.append((dx, dy))

            if len(set(translations)) == 1:
                dx, dy = translations[0]

                print("\tRotation:", rotation * 90)
                print("\tFlip:", flip)
                print("\tTranslation:", dx, dy    )

                return {
                    "rotation": rotation * 90,
                    "flip": flip,
                    "dx": dx,
                    "dy": dy,
                    "matrix": transformed
                }

    raise ValueError("No matching transformation found")


print("\n\nPart 2:")
known_positions = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}
result = find_transformation(matrix, known_positions)
transformed = result["matrix"]
row, col = np.argwhere(transformed == 2026)[0]
x = col + result["dx"]
y = row + result["dy"]

print(f"Light 2026 is at ({x}, {y})")