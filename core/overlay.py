# core/overlay.py

class CANNode:
    def __init__(self, name, xmin, xmax, ymin, ymax):
        self.name = name
        self.xmin = xmin
        self.xmax = xmax
        self.ymin = ymin
        self.ymax = ymax
        self.records = []
        self.neighbors = []

    def contains(self, x, y):
        return (
            self.xmin <= x <= self.xmax and
            self.ymin <= y <= self.ymax
        )

    def center(self):
        return (
            (self.xmin + self.xmax) / 2,
            (self.ymin + self.ymax) / 2
        )

    def add_neighbor(self, node):
        if node not in self.neighbors:
            self.neighbors.append(node)

    def area(self):
        return (self.xmax - self.xmin) * (self.ymax - self.ymin)


def create_initial_nodes():
    nodes = [
        CANNode("N1", 0, 50, 0, 50),
        CANNode("N2", 50, 100, 0, 50),
        CANNode("N3", 0, 50, 50, 100),
        CANNode("N4", 50, 100, 50, 100),
    ]
    for node in nodes:
        for other in nodes:
            if other != node:
                node.add_neighbor(other)
    return nodes


def strict_distribute(nodes, df):
    for n in nodes:
        n.records = []
    
    for _, row in df.iterrows():
        x, y = row["x"], row["y"]
        candidates = [n for n in nodes if n.contains(x, y)]
        if candidates:
            best = min(candidates, key=lambda n: len(n.records))
            best.records.append(row.to_dict())
    
    return nodes