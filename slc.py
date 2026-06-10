def slc(graph, d, k):
    class DSF:
        def __init__(self, elements):
            self.parent = {e: e for e in elements}
            self.rank = {e: 0 for e in elements}

        def find(self, x):
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]

        def union(self, x, y):
            rx, ry = self.find(x), self.find(y)
            if rx == ry:
                return False
            if self.rank[rx] < self.rank[ry]:
                rx, ry = ry, rx
            self.parent[ry] = rx
            if self.rank[rx] == self.rank[ry]:
                self.rank[rx] += 1
            return True

    nodes = list(graph.nodes)
    edges = sorted(graph.edges, key=lambda e: d(e))

    dsf = DSF(nodes)
    num_components = len(nodes)

    for edge in edges:
        if num_components == k:
            break
        if dsf.union(*edge):
            num_components -= 1

    clusters = {}
    for node in nodes:
        root = dsf.find(node)
        clusters.setdefault(root, set()).add(node)

    return frozenset(frozenset(c) for c in clusters.values())