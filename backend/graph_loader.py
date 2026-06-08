import os
import csv
import networkx as nx


def load_graph(csv_path=None):

    if csv_path is None:
        base_dir = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        csv_path = os.path.join(
            base_dir,
            "data",
            "roads.csv"
        )

    G = nx.DiGraph()

    with open(csv_path, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:

            u = row["u"]
            v = row["v"]

            distance = float(row["distance_m"])
            speed = float(row["speed_kph"])

            base_sec = distance / (speed * 1000 / 3600)

            G.add_edge(
                u,
                v,
                distance_m=distance,
                speed_kph=speed,
                toll=int(row["toll"]),
                one_way=int(row["one_way"]),
                road_class=row["road_class"],
                traffic_factor=1.0,
                base_sec=base_sec
            )

    return G


# -------- COST FUNCTIONS --------

def distance_cost(edge):
    return edge["distance_m"]


def time_cost(edge):
    return edge["base_sec"] * edge.get("traffic_factor", 1.0)


# -------- TEST --------

if __name__ == "__main__":

    G = load_graph()

    print("Graph Loaded Successfully")
    print("Nodes:", len(G.nodes()))
    print("Edges:", len(G.edges()))

    print("\nSample Nodes:")
    print(list(G.nodes())[:5])

    print("\nSample Edges:")
    print(list(G.edges(data=True))[:3])