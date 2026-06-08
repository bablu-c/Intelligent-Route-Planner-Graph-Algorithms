import networkx as nx
import matplotlib.pyplot as plt

from backend.graph_loader import load_graph
from backend.router import shortest_path

G = load_graph()

path, cost = shortest_path(
    G,
    "N0_0",
    "N4_4",
    "distance"
)

# Create layout
pos = nx.spring_layout(G, seed=42)

plt.figure(figsize=(12, 8))

# Draw all nodes
nx.draw_networkx_nodes(
    G,
    pos,
    node_size=500
)

# Draw all edges
nx.draw_networkx_edges(
    G,
    pos,
    arrows=True
)

# Draw labels
nx.draw_networkx_labels(
    G,
    pos,
    font_size=8
)

# Highlight shortest path
path_edges = list(zip(path[:-1], path[1:]))

nx.draw_networkx_edges(
    G,
    pos,
    edgelist=path_edges,
    width=4
)

plt.title("Shortest Route Visualization")
plt.axis("off")

plt.savefig("images/shortest_route.png")

plt.show()

print("\nImage saved:")
print("images/shortest_route.png")