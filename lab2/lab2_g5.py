"""Lab 2, variant 1: graph G5 (cities of the USA), source Seattle, destination Miami."""
import json
import numpy as np
import networkx as nx
from shortest_paths import distance_matrix, dijkstra, route, bellman_ford, floyd_warshall

CITIES = ["Seattle", "San Francisco", "Los Angeles", "Las Vegas", "Denver", "Minneapolis",
          "Dallas", "Chicago", "Washington DC", "Boston", "New York", "Miami"]
idx = {c: k for k, c in enumerate(CITIES)}
ROADS = [("Seattle", "Minneapolis", 2661), ("Seattle", "Denver", 2161), ("Seattle", "San Francisco", 1306),
         ("San Francisco", "Las Vegas", 919), ("San Francisco", "Los Angeles", 629),
         ("Los Angeles", "Las Vegas", 435), ("Las Vegas", "Denver", 1225), ("Las Vegas", "Dallas", 1983),
         ("Denver", "Minneapolis", 1483), ("Denver", "Dallas", 1258), ("Minneapolis", "Dallas", 1532),
         ("Minneapolis", "Chicago", 661), ("Chicago", "Boston", 1613), ("Chicago", "Washington DC", 1145),
         ("Boston", "Washington DC", 725), ("Boston", "New York", 338), ("New York", "Washington DC", 383),
         ("Dallas", "Washington DC", 2113), ("Dallas", "Miami", 2161), ("Washington DC", "Miami", 1709),
         ("New York", "Miami", 2145)]
S, T_DEST = idx["Seattle"], idx["Miami"]

M = distance_matrix(len(CITIES), [(idx[a], idx[b], w) for a, b, w in ROADS])
L, T, steps = dijkstra(M, S)                                    # 2.1
tree = [(CITIES[T[i]], CITIES[i], int(M[T[i], i])) for i in range(len(CITIES)) if T[i] != -1]   # 2.2
path = route(T, T_DEST)                                         # 2.3
L_bf, T_bf, rounds = bellman_ford(M, S)                         # 2.3* (Moodle): second method
D_fw = floyd_warshall(M)

G = nx.Graph()
G.add_weighted_edges_from(ROADS)
nx_dist = nx.single_source_dijkstra_path_length(G, "Seattle")
assert all(nx_dist[c] == L[idx[c]] for c in CITIES)
assert np.array_equal(L, L_bf) and np.array_equal(L, D_fw[S])
assert nx.dijkstra_path(G, "Seattle", "Miami") == [CITIES[k] for k in path]

RESULT = dict(cities=CITIES, roads=ROADS, M=[[None if x == np.inf else int(x) for x in r] for r in M],
              L=L.astype(int).tolist(), T=T.tolist(), tree=tree,
              path=[CITIES[k] for k in path], length=int(L[T_DEST]),
              path_edges=[int(M[a, b]) for a, b in zip(path, path[1:])],
              steps=[(CITIES[u], [None if x == np.inf else int(x) for x in Ls], [CITIES[i] for i in up])
                     for u, Ls, up in steps],
              bf_rounds=rounds, bf_T=T_bf.tolist())

if __name__ == "__main__":
    print("Shortest distances from Seattle:")
    for k, c in enumerate(CITIES):
        print(f"  {k + 1:2d} {c:14s} {int(L[k]):5d}  via {CITIES[T[k]] if T[k] >= 0 else '-'}")
    print("Path Seattle -> Miami:", " -> ".join(RESULT["path"]), "=",
          " + ".join(map(str, RESULT["path_edges"])), "=", RESULT["length"])
    print("Bellman-Ford rounds:", rounds, " same distances:", np.array_equal(L, L_bf))
    json.dump(RESULT, open("g5_results.json", "w"), indent=1)
