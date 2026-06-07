# core/routing.py
def greedy_route(start_node, target_x, target_y):
    path = [start_node.name]
    current = start_node
    
    for _ in range(10):
        if current.contains(target_x, target_y):
            break
        
        best_neighbor = None
        best_distance = float('inf')
        
        for neighbor in current.neighbors:
            cx, cy = neighbor.center()
            dist = ((cx - target_x) ** 2 + (cy - target_y) ** 2) ** 0.5
            if dist < best_distance:
                best_distance = dist
                best_neighbor = neighbor
        
        if best_neighbor and best_neighbor.name not in path:
            current = best_neighbor
            path.append(current.name)
        else:
            break
    
    return path