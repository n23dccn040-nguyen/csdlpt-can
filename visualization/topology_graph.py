# visualization/topology_graph.py
import matplotlib.pyplot as plt
import networkx as nx

def draw_topology(nodes):
    G = nx.Graph()
    for n in nodes:
        G.add_node(n.name)
    for n in nodes:
        for nb in n.neighbors:
            if n.name < nb.name:
                G.add_edge(n.name, nb.name)
    
    pos = {n.name: n.center() for n in nodes}
    
    fig, ax = plt.subplots(figsize=(8, 8))
    nx.draw(G, pos, with_labels=True, node_color="lightblue", 
            node_size=2000, font_size=12, font_weight="bold", ax=ax)
    ax.set_xlim(-5, 105)
    ax.set_ylim(-5, 105)
    return fig

def draw_networkx_path(nodes, path):
    G = nx.Graph()
    for n in nodes:
        G.add_node(n.name)
    for n in nodes:
        for nb in n.neighbors:
            if n.name < nb.name:
                G.add_edge(n.name, nb.name)
    
    pos = {n.name: n.center() for n in nodes}
    
    fig, ax = plt.subplots(figsize=(8, 8))
    nx.draw(G, pos, with_labels=True, node_color="lightgray", 
            node_size=2000, font_size=12, font_weight="bold", ax=ax)
    
    nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="orange", node_size=2500)
    edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
    nx.draw_networkx_edges(G, pos, edgelist=edges, width=3, edge_color="red")
    
    ax.set_xlim(-5, 105)
    ax.set_ylim(-5, 105)
    return fig