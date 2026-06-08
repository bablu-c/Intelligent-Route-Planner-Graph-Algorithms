import networkx as nx

from backend.graph_loader import (
    distance_cost,
    time_cost
)

from backend.multicriteria import (
    combined_cost
)


def shortest_path(
    G,
    source,
    destination,
    objective="distance"
):

    if source not in G:
        raise ValueError(f"Source {source} not in graph")

    if destination not in G:
        raise ValueError(f"Destination {destination} not in graph")

    # Select cost function
    if objective == "distance":

        weight_function = lambda u, v, d: distance_cost(d)

    elif objective == "time":

        weight_function = lambda u, v, d: time_cost(d)

    elif objective == "smart":

        weight_function = lambda u, v, d: combined_cost(d)

    else:
        raise ValueError(
            "Objective must be distance, time, or smart"
        )

    # Dijkstra shortest path
    path = nx.shortest_path(
        G,
        source=source,
        target=destination,
        weight=weight_function
    )

    cost = nx.shortest_path_length(
        G,
        source=source,
        target=destination,
        weight=weight_function
    )

    return path, round(cost, 2)


if __name__ == "__main__":

    from backend.graph_loader import load_graph

    G = load_graph()

    source = "N0_0"
    destination = "N4_4"

    print("\n===== DISTANCE ROUTE =====")

    path, cost = shortest_path(
        G,
        source,
        destination,
        "distance"
    )

    print("Route:")
    print(" -> ".join(path))
    print("Distance Cost:", cost)

    print("\n===== TIME ROUTE =====")

    path, cost = shortest_path(
        G,
        source,
        destination,
        "time"
    )

    print("Route:")
    print(" -> ".join(path))
    print("Time Cost:", cost)

    print("\n===== SMART ROUTE =====")

    path, cost = shortest_path(
        G,
        source,
        destination,
        "smart"
    )

    print("Route:")
    print(" -> ".join(path))
    print("Smart Cost:", cost)