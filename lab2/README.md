# Lab 2. Dijkstra's algorithm for shortest paths

Variant: 1

Shortest paths by Dijkstra's algorithm on graph G5 (12 cities of the USA, from https://www.hansolav.net/sql/graphs.html): distances from Seattle to all cities, the shortest path tree and the shortest path Seattle → Miami, checked by the Bellman–Ford and Floyd–Warshall algorithms. The second part is a graph of the main roads of Latvia (20 cities, 29 roads, OpenStreetMap data) with the shortest path Liepāja → Daugavpils.

| File | What it does |
|---|---|
| `shortest_paths.py` | Distance matrix, Dijkstra's algorithm in the form D(M) of the course, route, Bellman–Ford, Floyd–Warshall. |
| `lab2_g5.py` | Tasks 2.1–2.4 and 2.3*: graph G5, Seattle → Miami. Saves `g5_results.json`. |
| `lab2_latvia.py` | Tasks 2.5–2.6: road graph of Latvia, Liepāja → Daugavpils. Saves `latvia_results.json`. |
| `lab2_figures.py` | Draws the figures into `fig/`. |
| `latvia_osm.json` | City coordinates (Nominatim), road lengths and road shapes (OSRM) from OpenStreetMap data. |
| `fig/osm_latvia_z8.jpg` | OpenStreetMap view of Latvia at zoom 8, background of the map figures. © OpenStreetMap contributors |

## Run

From this folder:

```
python lab2_g5.py
python lab2_latvia.py
python lab2_figures.py
```
