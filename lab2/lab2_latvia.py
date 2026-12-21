"""Lab 2, tasks 2.5-2.7: the main roads between 20 cities of Latvia, shortest path Liepāja -> Daugavpils.

Vertices are cities, edges are main roads between neighbouring cities. The weight of an edge is the
driving distance in km along that road (OSRM on OpenStreetMap data, see latvia_osm.json).
Every road is two-way, so the distance matrix is symmetric.
"""
import json
import numpy as np
import networkx as nx
from shortest_paths import distance_matrix, dijkstra, route, bellman_ford, floyd_warshall

DATA = json.load(open("latvia_osm.json", encoding="utf-8"))
CITIES = list(DATA["cities"])
idx = {c: k for k, c in enumerate(CITIES)}
ROADS = [(a, b, w) for a, b, w, _ in DATA["roads"]]
SOURCE, DEST = "Liepāja", "Daugavpils"
S, T_DEST = idx[SOURCE], idx[DEST]

M = distance_matrix(len(CITIES), [(idx[a], idx[b], w) for a, b, w in ROADS])
L, T, steps = dijkstra(M, S)
path = route(T, T_DEST)
L_bf, T_bf, rounds = bellman_ford(M, S)
D_fw = floyd_warshall(M)

G = nx.Graph()
G.add_weighted_edges_from(ROADS)
nx_dist = nx.single_source_dijkstra_path_length(G, SOURCE)
assert all(abs(nx_dist[c] - L[idx[c]]) < 1e-9 for c in CITIES)
assert np.allclose(L, L_bf) and np.allclose(L, D_fw[S])
assert nx.dijkstra_path(G, SOURCE, DEST) == [CITIES[k] for k in path]

RESULT = dict(cities=CITIES, coords=DATA["cities"], roads=ROADS, source=SOURCE, dest=DEST,
              L=[round(float(x), 1) for x in L], T=T.tolist(),
              path=[CITIES[k] for k in path], length=round(float(L[T_DEST]), 1),
              path_edges=[float(M[a, b]) for a, b in zip(path, path[1:])],
              order=[CITIES[u] for u, _, _ in steps], bf_rounds=rounds,
              n_vertices=len(CITIES), n_edges=len(ROADS))

if __name__ == "__main__":
    print(f"{len(CITIES)} cities, {len(ROADS)} roads")
    for k, c in enumerate(CITIES):
        print(f"  {k + 1:2d} {c:11s} {L[k]:6.1f}  via {CITIES[T[k]] if T[k] >= 0 else '-'}")
    print("Path:", " -> ".join(RESULT["path"]), "=", " + ".join(map(str, RESULT["path_edges"])),
          "=", RESULT["length"], "km")
    print("Order:", RESULT["order"])
    print("Bellman-Ford rounds:", rounds)
    json.dump(RESULT, open("latvia_results.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
