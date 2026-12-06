with open(r'2026/2026-02-Fulminating_Farmland/2026-02-Fulminating_Farmland.txt') as f:
    lines = f.read()
    print(lines)

class Graph:
    def __init__(self, pattern):
        self.pattern = pattern
        self.current = self.pattern[0]
        self.distance = self.make_graph()

    
    def make_graph(self):
        return {
            start: {
                end: (end_index - start_index) % len(self.pattern) or len(self.pattern)
                for end_index, end in enumerate(self.pattern)
            }
            for start_index, start in enumerate(self.pattern)
        }

    def get_distance(self, program):
        distance = 0
        for next_node in program:
            distance += self.distance[self.current][next_node]
            self.current = next_node
        return distance

    def rearranged_distance(self, pattern):
        counter = {c: pattern.count(c) for c in set(pattern)}
        current = self.pattern[0]
        distance = 0
        rearranged = ""

        while counter:
            next_node = max(counter, key=lambda colour: self.distance[current][colour])
            count = counter.pop(next_node)
            distance += (count - 1) * len(self.pattern)
            distance += self.distance[current][next_node]
            rearranged += next_node * count
            current = next_node        
        return distance, rearranged
        
        

Farmland = Graph("roygbv")
print("Part 1: ",Farmland.get_distance(lines))
distance, rearranged = Farmland.rearranged_distance(lines)
print("Part 2: ", distance, "->", rearranged)
