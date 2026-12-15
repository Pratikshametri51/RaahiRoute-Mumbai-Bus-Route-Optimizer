
# 🚌 RaahiRoute – Smart Mumbai City Bus Route Optimizer

A graph-based public bus route planner for the Mumbai Metropolitan Region using Breadth-First Search (BFS), Dijkstra's Shortest Path Algorithm and Streamlit.

## 📌 Project Overview

RaahiRoute is a smart bus route optimization system developed using real General Transit Feed Specification (GTFS) data.

It integrates five municipal bus operators:
- BEST
- TMT
- NMMT
- KDMT
- VVMT

The application helps users explore bus stops, find routes, estimate fares and understand how graph algorithms identify optimal paths.

## 🎯 Objectives

- Build a directed graph using real bus transport data.
- Implement BFS and Dijkstra algorithms manually.
- Find routes based on distance, travel time and number of boardings.
- Visualize algorithm execution step by step.
- Estimate bus fares for different route options.
- Compare algorithm performance.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming |
| Streamlit | Web application |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Folium | Interactive maps |
| Plotly | Data visualization |
| PyArrow | Data storage |
| NetworkX | Independent algorithm verification |
| Pytest | Automated testing |

## 🧠 Algorithms Implemented

### 1. Breadth-First Search (BFS)

BFS explores the graph level by level using a FIFO queue.

It identifies paths containing the minimum number of edges.

Time Complexity: O(V + E)

### 2. Dijkstra's Algorithm

Dijkstra's algorithm finds the shortest path in a weighted graph using a priority queue.

It supports:
- Minimum geographical distance
- Minimum scheduled travel time

Time Complexity: O((V + E) log V)

### 3. Transfer-Aware Dijkstra

A route-expanded graph is used to minimize the number of bus boardings, with distance as a secondary objective.

## 📊 Dataset Information

The project uses real GTFS data covering the Mumbai Metropolitan Region.

| Dataset Metric | Count |
|---|---:|
| Bus Stops | 11,689 |
| Routes | 2,171 |
| Trips | 105,072 |
| Stop-time Records | 3,147,619 |
| Directed Bus Edges | 16,427 |

A supplementary OpenCity Mumbai BEST bus stops and depots dataset is also used.

## ✨ Key Features

1. Home Dashboard
2. Interactive Mumbai Bus Map
3. Smart Route Planner
4. Fare Estimation Centre
5. BFS Algorithm Visualizer
6. Dijkstra Algorithm Visualizer
7. Algorithm Comparison Dashboard
8. Dataset Explorer
9. About Project

## 📁 Project Structure

- `app.py` – Main Streamlit application
- `src/` – Data processing, graph construction and algorithms
- `app_pages/` – Application pages
- `data/` – Dataset and processed data
- `tests/` – Automated tests
- `scripts/` – Supporting scripts
- `README.md` – Project documentation

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/Pratikshametri51/RaahiRoute-Mumbai-Bus-Route-Optimizer.git
```

### Step 2: Open project directory

```bash
cd RaahiRoute-Mumbai-Bus-Route-Optimizer
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
streamlit run app.py
```

## 🧪 Testing

Run automated tests using:

```bash
pytest
```

## 📈 Experimental Results

The project compares BFS and Dijkstra using 200 randomly selected reachable stop pairs.

- BFS produced a longer path than Dijkstra in 83.5% of cases.
- Average additional path distance for BFS: 2.717 km.
- Transfer-aware search reduced mean bus boardings from 9.22 to 3.33.
- All 68 automated tests passed in the reported test run.

## 📸 Application Screenshots

Screenshots of the dashboard, interactive map, route planner and algorithm visualizers will be included here.

## 🚀 Future Enhancements

- Live bus tracking integration.
- Real-time traffic information.
- Improved arrival-time prediction.
- Mobile-friendly application.
- Additional route optimization techniques.

## 👨‍💻 Project Information

**Project Name:** RaahiRoute – Smart Mumbai City Bus Route Optimizer

**Domain:** Data Structures and Algorithms / Graph Theory

**Technology:** Python and Streamlit

**Academic Year:** 2026–27

**Institution:** [Your College / University Name]

**Developed by:** [Your Name]

## 📄 Documentation

Refer to the project report and presentation available in this repository.

## 📜 Disclaimer

This is an academic route-planning project using timetable data. It does not provide live bus tracking or real-time vehicle positions.
