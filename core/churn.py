# core/churn.py
from core.overlay import CANNode

def add_node(nodes):
    if not nodes:
        return nodes
    
    biggest = max(nodes, key=lambda n: n.area())
    
    width = biggest.xmax - biggest.xmin
    height = biggest.ymax - biggest.ymin
    
    if width >= height:
        mid = (biggest.xmin + biggest.xmax) / 2
        n1 = CANNode(biggest.name, biggest.xmin, mid, biggest.ymin, biggest.ymax)
        n2 = CANNode(f"N{len(nodes)+1}", mid, biggest.xmax, biggest.ymin, biggest.ymax)
    else:
        mid = (biggest.ymin + biggest.ymax) / 2
        n1 = CANNode(biggest.name, biggest.xmin, biggest.xmax, biggest.ymin, mid)
        n2 = CANNode(f"N{len(nodes)+1}", biggest.xmin, biggest.xmax, mid, biggest.ymax)
    
    for rec in biggest.records:
        x, y = rec['x'], rec['y']
        if n1.contains(x, y):
            n1.records.append(rec)
        else:
            n2.records.append(rec)
    
    new_nodes = [n for n in nodes if n != biggest]
    new_nodes.extend([n1, n2])
    
    for node in new_nodes:
        node.neighbors = []
        for other in new_nodes:
            if other != node:
                node.add_neighbor(other)
    
    return new_nodes

def remove_node(nodes, node_name):
    target = None
    for n in nodes:
        if n.name == node_name:
            target = n
            break
    
    if not target:
        return nodes
    
    recipient = min(target.neighbors, key=lambda n: len(n.records))
    recipient.records.extend(target.records)
    
    new_nodes = [n for n in nodes if n != target]
    for n in new_nodes:
        n.neighbors = []
        for other in new_nodes:
            if other != n:
                n.add_neighbor(other)
    
    return new_nodes