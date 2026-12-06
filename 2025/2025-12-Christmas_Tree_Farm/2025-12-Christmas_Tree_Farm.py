import numpy as np

class Field:
    def __init__(self, presents, regions):
        self.presents = presents
        self.presentsizes = [m.sum() for m in self.presents]
        self.regions = regions

        self.valid = 0
        for region in self.regions:
            self.valid += self.validField(region)

    def validField(self, region):
        # test size
        (x,y), presenti = region
        Area = x*y
        neededArea = 0
        for i, n in enumerate(presenti):
            neededArea += (n*self.presentsizes[i])
        if neededArea > Area:
            return 0

        if Area > 9 * sum(presenti):
            return 1

        print(Area-neededArea)
        print("I come Here")

        return 1


with open('2025-12-Christmas_Tree_Farm.txt') as f:
    parts = f.read().split("\n\n")
    packages = []
    for part in parts[:-1]:
        part = part.split("\n")[1:]
        matrix = np.array([[1 if ch == '#' else 0 for ch in row] for row in part])
        packages.append(matrix)
    print(packages)

    regions = []
    for part in parts[-1].split("\n"):
        part = [int(p) for p in part.replace("x", " ").replace(":", " ").split()]
        regions.append(((part[0],part[1]), part[2:]))
    print(regions)

    Regions = Field(packages, regions)
    print(Regions.valid)

