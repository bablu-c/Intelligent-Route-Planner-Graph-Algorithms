def apply_traffic(G, traffic_edges, factor=2.0):
    """
    Increase travel time on selected roads
    """
    for u, v in traffic_edges:
        if G.has_edge(u, v):
            G[u][v]["traffic_factor"] = factor


def reset_traffic(G):
    for u, v in G.edges():
        G[u][v]["traffic_factor"] = 1.0