import networkx as nx

from backend.graph_loader import load_graph


def heuristic(node1, node2):
    """
    Simple heuristic for A*
    Grid node names like N0_0, N4_4
    """

    x1, y1 = map(int, node1[1:].split("_"))
    x2, y2 = map(int, node2[1:].split("_"))

    return abs(x1 - x2) + abs(y1 - y2)


def astar_route(
    G,
    source,
    destination,
    weight="distance_m"
):

    path = nx.astar_path(
        G,
        source,
        destination,
        heuristic=lambda n1, n2: heuristic(n1, n2),
        weight=weight
    )

    cost = nx.astar_path_length(
        G,
        source,
        destination,
        heuristic=lambda n1, n2: heuristic(n1, n2),
        weight=weight
    )

    return path, cost


if __name__ == "__main__":

    G = load_graph()

    source = "N0_0"
    destination = "N4_4"

    path, cost = astar_route(
        G,
        source,
        destination
    )

    print("\n===== A* ROUTE =====")

    print("Route:")
    print(" -> ".join(path))

    print("\nCost:")
    print(round(cost, 2))