from fastapi import FastAPI
from backend.graph_loader import load_graph
from backend.router import shortest_path

app = FastAPI(
    title="Intelligent Route Planner API",
    description="Route Planning using Graph Algorithms",
    version="1.0"
)

# Graph Load
G = load_graph("data/roads.csv")


@app.get("/")
def home():
    return {
        "message": "Intelligent Route Planner API Running"
    }


@app.get("/route")
def get_route(
    source: str,
    destination: str,
    objective: str = "distance"
):
    try:

        path, cost = shortest_path(
            G,
            source,
            destination,
            objective
        )

        return {
            "source": source,
            "destination": destination,
            "objective": objective,
            "route": path,
            "total_cost": round(cost, 2)
        }

    except Exception as e:
        return {
            "error": str(e)
        }