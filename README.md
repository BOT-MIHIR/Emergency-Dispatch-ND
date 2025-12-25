# 🚨 Emergency Response Dispatch System for New Delhi (Healthcare + Fire) 🚑🔥

Welcome to the **Emergency Response Dispatch System** project — a comprehensive **DSA-driven simulation** of emergency services in New Delhi! This project is designed to leverage **core Data Structures & Algorithms (DSA)** concepts to model the city, optimize emergency response, and provide actionable insights for decision-making in critical situations.

---

## 📌 Table of Contents
1. Project Overview
2. Objectives
3. Datasets
4. Project Architecture
5. Milestones & Deliverables
6. DSA Concepts Used
7. Functional Features
8. Visualizations
9. How to Run
10. Insights & Analysis
11. Future Enhancements
12. Author

---

## 🏙️ Project Overview

The **Emergency Response Dispatch System** simulates real-world emergency scenarios in New Delhi, focusing on **medical emergencies** and **fire incidents**. The system uses a **graph-based city model**, leveraging roads and locations to compute **fastest routes**, select the **best facilities**, and visualize incident responses dynamically.

This project emphasizes **hands-on application of DSA concepts** including:

- Graph algorithms (BFS, DFS, Dijkstra, MST)
- Heaps and Priority Queues
- Hashing & Searching
- Greedy algorithms & Dynamic Programming
- Stacks, Queues, and efficient data handling

> ⚡ **Goal:** To design an efficient system that identifies the **nearest, fastest emergency facility** while analyzing city coverage, connectivity, and congestion.

---

## 🎯 Objectives

- Model New Delhi city as a **weighted undirected graph**
- Compute **shortest paths** for emergency incidents
- Implement **BFS & DFS** traversals to ensure city connectivity
- Identify and assign the **best hospital or fire station** for each incident
- Manage incidents using **FIFO and Priority Queues**
- Apply **MST** to optimize city-wide emergency coverage
- Provide **visual insights** through advanced plotting
- Deliver a professional, well-documented **DSA-based emergency system**

---

## 📊 Datasets

The system uses **four core datasets** stored as CSV files:

| Dataset | Description |
|---------|-------------|
| `locations.csv` | All city locations with `location_id`, `name`, `type` |
| `roads.csv` | Road connections with `source_id`, `destination_id`, `distance_km`, `traffic_delay_min` |
| `emergency_facilities.csv` | Hospitals & Fire Stations (`facility_id`, `location_id`, `facility_type`) |
| `incidents_sample.csv` | Sample emergency incidents (`incident_id`, `location_id`, `emergency_type`, `severity`) |

> ⚠️ All datasets are included in this repository and loaded using **Pandas**.

---

## 🏗️ Project Architecture

The system follows a **modular design**:

1. **Data Loading & Cleaning:** Using Pandas to preprocess CSVs.
2. **Graph Construction:** Weighted undirected graph built with **NetworkX**.
3. **Traversals:** BFS & DFS for connectivity and reachability analysis.
4. **Shortest Path Computation:** Dijkstra (custom + NetworkX) for fastest routes.
5. **Incident Management:** FIFO Queue + Priority Queue for severity-based handling.
6. **Facility Selection:** Algorithm to choose the **best hospital or fire station**.
7. **MST Analysis:** Minimum infrastructure to maintain connectivity.
8. **Visualization:** Matplotlib to show city network, incidents, facilities, and routes.
9. **Analytics:** Identify high-incident and congested areas using sorting & counting.

---

## 🟢 Milestones & Deliverables

### Milestone 1 — Core DSA Algorithms
- Data loading & preprocessing  
- Graph representation using NetworkX  
- BFS & DFS traversals  
- Dijkstra shortest path computation  
- Hashing for fast lookups  
- Visualization of city graph  
- ✅ Deliverable: Notebook + CSVs + Graph Screenshots

### Milestone 2 — Emergency Dispatch Optimization & Analysis
- Best facility selection for incidents  
- FIFO & Priority Queue incident management  
- MST for emergency coverage  
- Greedy & DP optimization for resource allocation  
- Advanced visualizations with highlighted paths & facilities  
- Sorting analytics for high-incident areas  
- ✅ Deliverable: Extended Notebook + Report + Screenshots

---

## 💻 DSA Concepts Used

| Concept | Primary Role | Key Algorithms/Structures |
|---------|--------------|--------------------------|
| Graph Representation | Model city topology, roads, and facilities | Weighted undirected graph via NetworkX |
| BFS & DFS Traversals | Validate reachability, discover connected regions | Breadth-First Search, Depth-First Search |
| Shortest Path Planning | Compute optimal dispatch routes | Dijkstra’s algorithm (custom + NetworkX) |
| Minimum Spanning Tree | Plan minimal infrastructure coverage | Kruskal/Prim MST from NetworkX |
| Hash-Based Lookups | Enable O(1) access to locations and facilities | Python dicts, fixed-size hash array |
| Queue & Stack Management | Orchestrate incident processing flows | collections.deque for FIFO, list as stack |
| Priority Scheduling | Prioritize severe incidents | heapq-based priority queue |
| Greedy & Dynamic Programming | Optimize resource allocation under constraints | Greedy selection heuristics, 0/1 knapsack DP |

---

## 🚀 Functional Features

- **Automated Facility Selection:** Finds nearest & fastest hospital/fire station  
- **Shortest Route Computation:** Returns optimal path and estimated cost  
- **Incident Queues:** Handles incidents efficiently (FIFO & Priority)  
- **Connectivity Analysis:** Detects poorly connected regions  
- **MST Analysis:** Determines minimal infrastructure to maintain connectivity  
- **Dynamic Visualizations:** Shows city graph, incidents, facilities, and selected paths  
- **Analytics:** Highlights top congested and high-incident areas

---

## 📈 Visualizations

- **City Graph:** Nodes = Locations; Edges = Roads; Edge weight = distance + traffic delay  
- **Traversals:** BFS & DFS order visualization  
- **Shortest Paths:** Selected routes for incidents  
- **MST:** Minimum infrastructure edges highlighted  
- **Incident Highlights:** Top incidents & congestion analysis  
- **Color Coding:** General nodes blue, hospitals green, fire stations black, incidents yellow for quick visual scan

> 🎨 All visualizations created using **Matplotlib** for clarity and professional presentation.

---

## 🛠️ How to Run

1. Clone the repository:

```
git clone https://github.com/yourusername/Emergency-Response-DSA.git
cd Emergency-Response-DSA
```

2. Install required Python packages:

```
pip install pandas networkx matplotlib
```

3. Open the Jupyter Notebook:

```
jupyter notebook Emergency_Dispatch_Project.ipynb
```

---

## 🔍 Insights & Analysis

- Evaluate coverage gaps by comparing facility reach with incident density  
- Track congested edges and propose alternative routing strategies  
- Rank locations by incident severity to prioritize resource allocation  
- Summarize algorithmic performance (time & space complexity) for core routines

---

## 🔮 Future Enhancements

- Integrate live traffic data to adjust travel times dynamically  
- Expand incident types to include police or disaster response scenarios  
- Add reinforcement learning or heuristic search for dispatch optimization  
- Convert notebook into a modular Python package or web dashboard  
- Incorporate simulation playback with animated routing steps

---

## 👤 Author

*** Project created by Mihir Suhanda ***
