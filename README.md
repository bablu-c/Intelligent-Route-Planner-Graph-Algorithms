# Intelligent Route Planner using Graph Algorithms

An Intelligent Route Planner built using Python, NetworkX and FastAPI implementing Dijkstra, A* Search, BFS/DFS Traversal, Dynamic Traffic Simulation, Smart Routing and Multi-Criteria Path Optimization.

## Features

- Dijkstra Shortest Path Algorithm
- A* Search Algorithm
- BFS Traversal
- DFS Traversal
- Dynamic Traffic Simulation
- Distance Based Routing
- Time Based Routing
- Smart Multi-Criteria Routing
- FastAPI REST API
- Graph Visualization

## Tech Stack

- Python
- FastAPI
- NetworkX
- Pandas
- Matplotlib

## Project Structure

```
Intelligent-Route-Planner-Graph-Algorithms
│
├── backend/
│   ├── app.py
│   ├── graph_loader.py
│   ├── router.py
│   ├── astar.py
│   ├── traversal.py
│   ├── multicriteria.py
│   ├── dynamics.py
│   └── visualization.py
│
├── data/
│   └── roads.csv
│
├── tests/
│   └── test_routing.py
│
├── outputs/
├── images/
├── requirements.txt
└── README.md
```

## Installation

### Clone Repository

```bash
git clone https://github.com/bablu-c/Intelligent-Route-Planner-Graph-Algorithms.git
cd Intelligent-Route-Planner-Graph-Algorithms
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Run FastAPI Server

```bash
uvicorn backend.app:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## API Example

### Distance Route

```text
/route?source=N0_0&destination=N4_4&objective=distance
```

### Time Route

```text
/route?source=N0_0&destination=N4_4&objective=time
```

### Smart Route

```text
/route?source=N0_0&destination=N4_4&objective=smart
```

## Algorithms Implemented

- Dijkstra Algorithm
- A* Search Algorithm
- Breadth First Search (BFS)
- Depth First Search (DFS)
- Dynamic Traffic Simulation
- Multi-Criteria Route Optimization

## Future Improvements

- Interactive Route Map
- Real-Time Traffic Integration
- React Frontend
- Docker Deployment
- Cloud Hosting

## Author

Bablu Kumar

GitHub:
https://github.com/bablu-c