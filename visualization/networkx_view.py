import networkx as nx
import matplotlib.pyplot as plt


# =====================================================
# BUILD GRAPH FROM YOUR CAN STRUCTURE
# =====================================================

def build_graph(nodes):

    G = nx.Graph()

    for node in nodes:
        G.add_node(node.name)

    for node in nodes:
        for neighbor in node.neighbors:
            # tránh duplicate edge
            if not G.has_edge(node.name, neighbor.name):
                G.add_edge(node.name, neighbor.name)

    return G


# =====================================================
# TOPOLOGY VISUALIZATION
# =====================================================

def draw_networkx_topology(nodes):

    G = build_graph(nodes)

    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(6, 4))

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=900,
        edge_color="gray"
    )

    plt.title("CAN Network Topology (NetworkX)")
    return plt


# =====================================================
# ROUTING PATH HIGHLIGHT
# =====================================================

def draw_networkx_path(nodes, path):

    G = build_graph(nodes)

    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(6, 4))

    # draw base graph
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightgray",
        node_size=900,
        edge_color="gray"
    )

    # highlight nodes in path
    nx.draw_networkx_nodes(
        G,
        pos,
        nodelist=path,
        node_color="orange",
        node_size=1000
    )

    # highlight edges in path
    edges = [
        (path[i], path[i+1])
        for i in range(len(path)-1)
    ]

    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=edges,
        width=3,
        edge_color="red"
    )

    plt.title("CAN Routing Path (Greedy)")
    return plt