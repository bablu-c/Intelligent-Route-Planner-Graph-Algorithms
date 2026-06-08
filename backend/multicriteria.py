def combined_cost(edge,
                  distance_weight=0.5,
                  time_weight=0.4,
                  toll_weight=0.1):

    distance = edge["distance_m"]

    time = edge["base_sec"] * edge.get(
        "traffic_factor",
        1.0
    )

    toll = edge["toll"] * 100

    return (
        distance_weight * distance
        +
        time_weight * time
        +
        toll_weight * toll
    )