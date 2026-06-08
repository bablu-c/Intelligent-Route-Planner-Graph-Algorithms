import csv

def write_grid(n=5, spacing_m=300):
    rows = []

    def node_id(i, j):
        return f"N{i}_{j}"

    coords = {}

    # Create nodes
    for i in range(n):
        for j in range(n):
            lat = 12.90 + i * 0.002
            lon = 77.50 + j * 0.002
            coords[node_id(i, j)] = (lat, lon)

    def add(u, v, dist, speed, toll, one_way, road_class):
        lat_u, lon_u = coords[u]
        lat_v, lon_v = coords[v]

        rows.append([
            u, v,
            lat_u, lon_u,
            lat_v, lon_v,
            dist,
            speed,
            toll,
            one_way,
            road_class
        ])

    # Normal roads
    for i in range(n):
        for j in range(n):

            if j + 1 < n:
                u = node_id(i, j)
                v = node_id(i, j + 1)

                add(u, v, spacing_m, 40, 0, 0, "residential")
                add(v, u, spacing_m, 40, 0, 0, "residential")

            if i + 1 < n:
                u = node_id(i, j)
                v = node_id(i + 1, j)

                add(u, v, spacing_m, 35, 0, 0, "residential")
                add(v, u, spacing_m, 35, 0, 0, "residential")

    # Fast toll road
    for j in range(n - 1):
        u = node_id(2, j)
        v = node_id(2, j + 1)

        add(u, v, spacing_m, 70, 1, 0, "primary")
        add(v, u, spacing_m, 70, 1, 0, "primary")

    # One-way shortcut
    add(
        node_id(0, 0),
        node_id(1, 1),
        int(spacing_m * 1.4),
        50,
        0,
        1,
        "link"
    )

    with open("data/roads.csv", "w", newline="") as f:
        writer = csv.writer(f)

        writer.writerow([
            "u",
            "v",
            "lat_u",
            "lon_u",
            "lat_v",
            "lon_v",
            "distance_m",
            "speed_kph",
            "toll",
            "one_way",
            "road_class"
        ])

        writer.writerows(rows)

    print("roads.csv generated successfully!")

if __name__ == "__main__":
    write_grid()