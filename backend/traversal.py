from collections import deque
from backend.graph_loader import load_graph


def bfs(G, start):
    visited = set()
    queue = deque([start])

    result = []

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.add(node)
            result.append(node)

            for neighbor in G.neighbors(node):
                if neighbor not in visited:
                    queue.append(neighbor)

    return result


def dfs(G, start):
    visited = set()
    result = []

    def dfs_recursive(node):
        visited.add(node)
        result.append(node)

        for neighbor in G.neighbors(node):
            if neighbor not in visited:
                dfs_recursive(neighbor)

    dfs_recursive(start)

    return result


if __name__ == "__main__":

    G = load_graph()

    print("===== BFS Traversal =====")
    print(" -> ".join(bfs(G, "N0_0")))

    print("\n===== DFS Traversal =====")
    print(" -> ".join(dfs(G, "N0_0")))