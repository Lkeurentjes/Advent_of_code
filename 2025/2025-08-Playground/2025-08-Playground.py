import numpy as np
from scipy.spatial import KDTree
from scipy.sparse.csgraph import minimum_spanning_tree


class Graph3D:
    def __init__(self,coords):
        self.Points = np.array(coords)
        self.tree = KDTree(self.Points)


    def NeirestNeighbourClusters(self, number=10):
        n = len(self.Points)
        # Full pairwise distance matrix (vectorized)
        dist_matrix = np.linalg.norm(self.Points[:, None] - self.Points, axis=2)

        # Build MST (has exactly n-1 edges if n>0)
        mst = minimum_spanning_tree(dist_matrix)

        # Extract edges and aligned weights
        rows, cols = mst.nonzero()
        weights = mst[rows, cols].A1  # ensures alignment
        order = np.argsort(weights)
        edges = np.column_stack((rows, cols))[order]
        weights = weights[order]

        # You can only add at most n-1 edges from the MST
        # Adding k edges can create up to k+1 nodes touched, but union-find counts all nodes
        max_edges = len(edges)
        k = max(0, min(number - 1, max_edges))

        # Disjoint-set (union-find) over all n nodes
        parent = np.arange(n)
        size = np.ones(n, dtype=int)

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]  # path compression
                a = parent[a]
            return a

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            # union by size
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            return True

        # Add the k smallest MST edges
        for i in range(k):
            u, v = edges[i]
            union(u, v)

        # Count sizes of all components (including isolated nodes)
        comp_sizes = {}
        for v in range(n):
            r = find(v)
            comp_sizes[r] = comp_sizes.get(r, 0) + 1

        sizes = sorted(comp_sizes.values(), reverse=True)
        # If there are fewer than 3 components, pad with 1s (consistent with isolated nodes)
        while len(sizes) < 3:
            sizes.append(1)
        return int(np.prod(sizes[:3]))


    # def NeirestNeighbourClusters(self, number=10):
    #     # Compute full distance matrix ONCE
    #     dist_matrix = np.linalg.norm(self.Points[:, None] - self.Points, axis=2)
    #
    #     # Build MST
    #     mst = minimum_spanning_tree(dist_matrix)
    #     edges = np.array(mst.nonzero()).T  # (row, col) pairs
    #
    #     # Sort edges by weight
    #     weights = mst.data
    #     sorted_idx = np.argsort(weights)
    #     edges = edges[sorted_idx]
    #     # print(edges)
    #
    #     count, small = 0,0
    #     clusters = []
    #     while count < number-1:
    #         x, y = edges[small]
    #         small += 1
    #
    #         clusterX = None
    #         clusterY = None
    #         for i, c in enumerate(clusters):
    #             if x in c:
    #                 clusterX = i
    #             if y in c:
    #                 clusterY = i
    #
    #         if clusterX is not None and clusterY is not None:
    #             if clusterX == clusterY:
    #                 continue
    #             clusters[clusterX].update(clusters[clusterY])
    #             clusters.pop(clusterY)
    #         elif clusterX is None and clusterY is None:
    #             clusters.append({x, y})
    #         elif clusterX is not None:
    #             clusters[clusterX].add(y)
    #         elif clusterY is not None:
    #             clusters[clusterY].add(x)
    #         count += 1
    #         # print(clusters)
    #
    #     # print(clusters)
    #     sizes = [len(c) for c in clusters]
    #     result = np.prod(sorted(sizes, reverse=True)[:3])
    #     return result


    # def NeirestNeighbourClusters(self, number=10):
    #     distsAll, idxAll = self.tree.query(self.Points, k=len(self.Points))  # shape: (n_points, k)
    #     print(distsAll)
    #     print(idxAll)
    #     distsflat = distsAll.flatten()
    #     nonzero = distsflat[distsflat != 0]
    #
    #     count, small = 0,0
    #     clusters = []
    #     while count < number-1:
    #         smallest = np.sort(nonzero)[small]
    #         rows, cols = np.where(np.isclose(distsAll, smallest, atol=1e-12))
    #
    #         for i, j in zip(rows, cols):
    #             to = idxAll[i, j]  # actual neighbor point index
    #             # print(f"Matrix position (row={i}, col={j}) -> edge ({i} ↔ {to})")
    #
    #             clusterI = None
    #             ClusterTo = None
    #             for x, c in enumerate(clusters):
    #                 if i in c:
    #                     clusterI = x
    #                 if to in c:
    #                     ClusterTo = x
    #
    #             if clusterI is not None and ClusterTo is not None:
    #                 if clusterI == ClusterTo:
    #                     continue
    #                 clusters[clusterI].update(clusters[ClusterTo])
    #                 clusters.pop(ClusterTo)
    #             elif clusterI is None and ClusterTo is None:
    #                 clusters.append({i, to})
    #             elif clusterI is not None:
    #                 clusters[clusterI].add(to)
    #             elif ClusterTo is not None:
    #                 clusters[ClusterTo].add(i)
    #             count += 1
    #             print(clusters)
    #
    #         small += 1
    #     print(clusters)
    #     sizes = [len(c) for c in clusters]
    #     result = np.prod(sorted(sizes, reverse=True)[:3])
    #     return result

with open('2025-08-Playground.txt') as f:
    lines = [(int(line.split(",")[0]),int(line.split(",")[1]),int(line.split(",")[2])) for line in f.read().splitlines()]
    G = Graph3D(lines)
    print(G.NeirestNeighbourClusters(10))
    print(G.NeirestNeighbourClusters(1000))
