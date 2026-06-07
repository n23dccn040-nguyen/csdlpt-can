# core/metrics.py
def calculate_average_hops(df, nodes, route_func):
    if df is None or df.empty or not nodes:
        return 0
    
    total_hops = 0
    sample_size = min(50, len(df))
    
    for i in range(sample_size):
        try:
            row = df.iloc[i]
            path = route_func(nodes[0], row["x"], row["y"])
            total_hops += len(path) - 1
        except:
            continue
    
    return total_hops / sample_size if sample_size > 0 else 0