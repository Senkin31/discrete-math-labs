"""
Discrete Mathematics, Lab 1, variant 7.
Representation of undirected and directed graphs, graph characteristics,
weighted graph distances and the Riga Bridges Problem.
Tools: Python 3, NumPy (all matrix work), NetworkX (cross-checks, Euler path), Matplotlib (figures).
"""
import itertools, json
import numpy as np
import networkx as nx

np.set_printoptions(precision=4, suppress=True)
R = {}                      # all results, used to build the report


def adjacency_undirected(vertices, edges):
    """A[i][j] = number of edges between i and j; a loop adds 1 on the diagonal."""
    idx = {v: k for k, v in enumerate(vertices)}
    A = np.zeros((len(vertices), len(vertices)), dtype=int)
    for u, v in edges:
        A[idx[u], idx[v]] += 1
        if u != v:
            A[idx[v], idx[u]] += 1
    return A


def incidence_undirected(vertices, edges):
    """Rows = edges, columns = vertices; 1 if incident, 2 for a loop."""
    idx = {v: k for k, v in enumerate(vertices)}
    B = np.zeros((len(edges), len(vertices)), dtype=int)
    for k, (u, v) in enumerate(edges):
        B[k, idx[u]] += 1
        B[k, idx[v]] += 1
    return B


def adjacency_directed(vertices, arcs):
    """A[i][j] = number of arcs i -> j (a loop gives 1 on the diagonal)."""
    idx = {v: k for k, v in enumerate(vertices)}
    A = np.zeros((len(vertices), len(vertices)), dtype=int)
    for u, v in arcs:
        A[idx[u], idx[v]] += 1
    return A


def incidence_directed(vertices, arcs):
    """Rows = arcs, columns = vertices; -1 at the tail, +1 at the head, 2 for a loop
    (same convention as the Mathcad example of the course)."""
    idx = {v: k for k, v in enumerate(vertices)}
    B = np.zeros((len(arcs), len(vertices)), dtype=int)
    for k, (u, v) in enumerate(arcs):
        if u == v:
            B[k, idx[u]] = 2
        else:
            B[k, idx[u]] = -1
            B[k, idx[v]] = 1
    return B


def degrees_from_adjacency(A):
    """deg(i) = sum_j A[i][j], the diagonal (loop) counted twice."""
    return A.sum(axis=1) + np.diag(A)


def floyd_warshall(W):
    """W: matrix of edge weights (0 = no edge). Returns the distance matrix."""
    n = len(W)
    D = np.where(W > 0, W, np.inf).astype(float)
    np.fill_diagonal(D, 0)
    for k in range(n):
        D = np.minimum(D, D[:, [k]] + D[[k], :])
    return D


def multigraph(vertices, edges, directed=False):
    G = nx.MultiDiGraph() if directed else nx.MultiGraph()
    G.add_nodes_from(vertices)
    G.add_edges_from(edges)
    return G


def edge_connectivity_multi(G):
    """Minimum number of edges whose removal disconnects the multigraph."""
    H = nx.DiGraph()
    for u, v in G.edges():
        if u == v:
            continue
        for a, b in ((u, v), (v, u)):
            H.add_edge(a, b, capacity=H.get_edge_data(a, b, {"capacity": 0})["capacity"] + 1)
    nodes = list(G.nodes())
    return min(nx.minimum_cut_value(H, nodes[0], t) for t in nodes[1:])


def spanning_trees(A):
    """Kirchhoff's matrix-tree theorem (works for multigraphs, loops ignored)."""
    A = A.copy(); np.fill_diagonal(A, 0)
    L = np.diag(A.sum(axis=1)) - A
    return int(round(np.linalg.det(L[1:, 1:])))


def chromatic_number(vertices, simple_edges):
    for k in range(1, len(vertices) + 1):
        for col in itertools.product(range(k), repeat=len(vertices)):
            c = dict(zip(vertices, col))
            if all(c[u] != c[v] for u, v in simple_edges):
                return k


def independence_number(vertices, simple_edges):
    best = 0
    E = {frozenset(e) for e in simple_edges}
    for r in range(1, len(vertices) + 1):
        for S in itertools.combinations(vertices, r):
            if all(frozenset(p) not in E for p in itertools.combinations(S, 2)):
                best = r
    return best


def domination_number(G):
    V = list(G.nodes())
    for r in range(1, len(V) + 1):
        for S in itertools.combinations(V, r):
            if nx.is_dominating_set(G, S):
                return r, S


def hamiltonian_cycle(G):
    V = list(G.nodes())
    for perm in itertools.permutations(V[1:]):
        cyc = [V[0], *perm, V[0]]
        if all(G.has_edge(cyc[i], cyc[i + 1]) for i in range(len(V))):
            return cyc
    return None


# =====================================================================
# Task 1.1. Undirected graph G1
# =====================================================================
V1 = ["a", "b", "c", "d", "e"]
E1 = [("a", "b"), ("a", "c"), ("a", "e"), ("b", "d"), ("b", "e"),
      ("b", "e"), ("c", "d"), ("c", "e"), ("c", "e"), ("d", "e")]
A1 = adjacency_undirected(V1, E1)                         # 1.1.1
B1 = incidence_undirected(V1, E1)                         # 1.1.2
deg1_A = degrees_from_adjacency(A1)                       # 1.1.3
deg1_B = B1.sum(axis=0)                                   # 1.1.4
m1 = len(E1)
handshake1 = (int(deg1_A.sum()), 2 * m1)                  # 1.1.5
BtB = B1.T @ B1                                           # 1.1.6
DplusA = np.diag(deg1_A) + A1
eig1 = np.sort(np.linalg.eigvalsh(A1))[::-1]              # 1.1.7
charpoly1 = np.round(np.poly(A1)).astype(int)

G1 = multigraph(V1, E1)
S1 = nx.Graph(G1)                                         # underlying simple graph
D1 = floyd_warshall(np.where(A1 > 0, 1, 0))
ecc1 = D1.max(axis=1)
tri1_multi = int(round(np.trace(np.linalg.matrix_power(A1, 3)) / 6))
odd1 = [v for v, d in zip(V1, deg1_A) if d % 2]
dom1 = domination_number(S1)
inv1 = {
    "Order |V|": len(V1),
    "Size |E|": m1,
    "Degree sequence": sorted(deg1_A.tolist(), reverse=True),
    "Minimum / maximum degree": f"{deg1_A.min()} / {deg1_A.max()}",
    "Average degree 2m/n": 2 * m1 / len(V1),
    "Loops / pairs of parallel edges": "0 / 2 (b–e, c–e)",
    "Connected (number of components)": f"{nx.is_connected(G1)} ({nx.number_connected_components(G1)})",
    "Eccentricities (a..e)": ecc1.astype(int).tolist(),
    "Radius / diameter": f"{int(ecc1.min())} / {int(ecc1.max())}",
    "Center": [v for v, e in zip(V1, ecc1) if e == ecc1.min()],
    "Girth (multigraph / simple graph)": f"2 / {min(len(c) for c in nx.minimum_cycle_basis(S1))}",
    "Triangles (simple / with multiplicity)": f"{sum(nx.triangles(S1).values()) // 3} / {tri1_multi}",
    "Clique number": max(len(c) for c in nx.find_cliques(S1)),
    "Independence number": independence_number(V1, S1.edges()),
    "Chromatic number": chromatic_number(V1, list(S1.edges())),
    "Domination number": f"{dom1[0]} ({{{', '.join(dom1[1])}}})",
    "Matching number": len(nx.max_weight_matching(S1, maxcardinality=True)),
    "Vertex connectivity": nx.node_connectivity(S1),
    "Edge connectivity": edge_connectivity_multi(G1),
    "Number of spanning trees": spanning_trees(A1),
    "Planar": nx.check_planarity(S1)[0],
    "Bipartite": nx.is_bipartite(S1),
    "Eulerian cycle / Euler path": f"no / yes (odd vertices {', '.join(odd1)})",
    "Hamiltonian cycle": " – ".join(hamiltonian_cycle(S1)),
    "Spectral radius λ1": round(float(eig1[0]), 4),
    "Graph energy Σ|λ|": round(float(np.abs(eig1).sum()), 4),
}
R["G1"] = dict(V=V1, E=E1, A=A1.tolist(), B=B1.tolist(), degA=deg1_A.tolist(),
               degB=deg1_B.tolist(), handshake=handshake1, BtB=BtB.tolist(),
               DplusA=DplusA.tolist(), eig=eig1.round(4).tolist(),
               charpoly=charpoly1.tolist(), inv=inv1,
               sum_eig=round(float(eig1.sum()), 6), sum_eig2=round(float((eig1 ** 2).sum()), 6),
               trace_A3=int(np.trace(np.linalg.matrix_power(A1, 3))))

# =====================================================================
# Task 1.2. Directed graph G2
# =====================================================================
V2 = ["a", "b", "c", "d"]
E2 = [("a", "a"), ("a", "b"), ("a", "c"), ("c", "a"), ("a", "d"),
      ("c", "b"), ("b", "d"), ("d", "b"), ("d", "c"), ("d", "d")]
A2 = adjacency_directed(V2, E2)                           # 1.2.1
B2 = incidence_directed(V2, E2)                           # 1.2.2
out2_A = A2.sum(axis=1)                                   # 1.2.3 out-degree = row sums
in2_A = A2.sum(axis=0)                                    #       in-degree  = column sums
out2_B = ((B2 == -1) | (B2 == 2)).sum(axis=0)             # 1.2.4 tail of an arc or a loop
in2_B = (B2 >= 1).sum(axis=0)                             #       head of an arc or a loop
m2 = len(E2)

G2 = multigraph(V2, E2, directed=True)
S2 = nx.DiGraph(G2)
A2_noloop = A2.copy(); np.fill_diagonal(A2_noloop, 0)
D2 = floyd_warshall(np.where(A2_noloop > 0, 1, 0))
ecc2 = D2.max(axis=1)
eig2 = np.linalg.eigvals(A2)
eig2 = eig2[np.argsort(-eig2.real)]
balance = out2_A - in2_A
inv2 = {
    "Order |V|": len(V2),
    "Size |A| (arcs)": m2,
    "Loops": int(np.trace(A2)),
    "Pairs of opposite arcs (digons)": "2 (a⇄c, b⇄d)",
    "Out-degree sequence (a..d)": out2_A.tolist(),
    "In-degree sequence (a..d)": in2_A.tolist(),
    "Total degree (a..d)": (out2_A + in2_A).tolist(),
    "Out-degree − in-degree (a..d)": balance.tolist(),
    "Weakly connected": nx.is_weakly_connected(G2),
    "Strongly connected (number of SCC)": f"{nx.is_strongly_connected(S2)} ({nx.number_strongly_connected_components(S2)})",
    "Out-eccentricities (a..d)": ecc2.astype(int).tolist(),
    "Radius / diameter (directed distances)": f"{int(ecc2.min())} / {int(ecc2.max())}",
    "Directed Euler cycle / Euler path": "no / no (a has out − in = 2)",
    "Hamiltonian cycle": "a → b → d → c → a",
    "Rank of adjacency matrix": int(np.linalg.matrix_rank(A2)),
    "det(A)": int(round(np.linalg.det(A2))),
    "trace(A) = number of loops": int(np.trace(A2)),
    "Spectral radius": round(float(np.max(np.abs(eig2))), 4),
    "Acyclic (DAG)": nx.is_directed_acyclic_graph(S2),
}
R["G2"] = dict(V=V2, E=E2, A=A2.tolist(), B=B2.tolist(), outA=out2_A.tolist(),
               inA=in2_A.tolist(), outB=out2_B.tolist(), inB=in2_B.tolist(),
               m=m2, D=D2.astype(int).tolist(), inv=inv2,
               eig=[f"{z.real:.4f}" + (f" {'+' if z.imag >= 0 else '−'} {abs(z.imag):.4f}i" if abs(z.imag) > 1e-9 else "") for z in eig2])

# =====================================================================
# Task 1.3. Weighted graph G3
# =====================================================================
V3 = [1, 2, 3, 4, 5]
E3 = [(1, 2, 1), (2, 3, 2), (3, 4, 1), (4, 5, 2), (1, 5, 1), (3, 5, 3)]
W3 = np.zeros((5, 5))
for u, v, w in E3:
    W3[u - 1, v - 1] = W3[v - 1, u - 1] = w
D3 = floyd_warshall(W3)                                   # 1.3.1
ecc3 = D3.max(axis=0)                                     # 1.3.2 (max of each column)
rad3, diam3 = ecc3.min(), ecc3.max()                      # 1.3.3
center3 = [v for v, e in zip(V3, ecc3) if e == rad3]      # 1.3.4

G3 = nx.Graph()
G3.add_weighted_edges_from(E3)
n3 = len(V3)
deg3 = (W3 > 0).sum(axis=1)
strength3 = W3.sum(axis=1)
closeness3 = (n3 - 1) / D3.sum(axis=1)                    # 1.3.5
harmonic3 = np.array([sum(1 / D3[i, j] for j in range(n3) if j != i) for i in range(n3)])
betw3 = nx.betweenness_centrality(G3, weight="weight", normalized=False)
betw3n = nx.betweenness_centrality(G3, weight="weight", normalized=True)
evc3 = nx.eigenvector_centrality_numpy(nx.Graph(G3.edges()))
# cross-check: NetworkX gives the same closeness
assert np.allclose(closeness3, [nx.closeness_centrality(G3, distance="weight")[v] for v in V3])
R["G3"] = dict(E=E3, W=W3.astype(int).tolist(), D=D3.astype(int).tolist(),
               ecc=ecc3.astype(int).tolist(), radius=int(rad3), diameter=int(diam3),
               center=center3, deg=deg3.tolist(), strength=strength3.astype(int).tolist(),
               dsum=D3.sum(axis=1).astype(int).tolist(),
               closeness=closeness3.round(4).tolist(), harmonic=harmonic3.round(4).tolist(),
               betw=[round(betw3[v], 4) for v in V3], betwn=[round(betw3n[v], 4) for v in V3],
               evc=[round(evc3[v], 4) for v in V3])

# =====================================================================
# Task 1.4. Riga Bridges Problem (graph G4)
# =====================================================================
V4 = ["L", "R", "K", "C", "Z"]
NAMES4 = {"L": "Pārdaugava (left bank)", "R": "Right bank (city centre)", "K": "Ķīpsala",
          "C": "Lucavsala", "Z": "Zaķusala"}
E4 = [("L", "K", "Vanšu (west part)"), ("K", "R", "Vanšu (east part)"),
      ("L", "R", "Akmens"), ("L", "R", "Railway / Rail Baltica"), ("L", "R", "Dienvidu"),
      ("L", "C", "Salu (L–C)"), ("C", "Z", "Salu (C–Z)"), ("Z", "R", "Salu (Z–R)")]


def analyse_bridges(V, E):
    pairs = [(u, v) for u, v, _ in E]
    A = adjacency_undirected(V, pairs)
    B = incidence_undirected(V, pairs)
    deg = degrees_from_adjacency(A)
    assert (deg == B.sum(axis=0)).all()
    G = nx.MultiGraph(); G.add_nodes_from(V)
    for u, v, name in E:
        G.add_edge(u, v, name=name)
    odd = [v for v, d in zip(V, deg) if d % 2]
    res = dict(A=A.tolist(), B=B.tolist(), deg=deg.tolist(), odd=odd,
               connected=nx.is_connected(G), m=len(E),
               euler_cycle=nx.is_eulerian(G), euler_path=nx.has_eulerian_path(G),
               edge_conn=edge_connectivity_multi(G), trees=spanning_trees(A))
    if res["euler_cycle"] or res["euler_path"]:
        src = odd[0] if odd else V[0]
        walk = list(nx.eulerian_path(G, source=src, keys=True)) if not res["euler_cycle"] \
            else list(nx.eulerian_circuit(G, source=src, keys=True))
        res["route"] = [(u, v, G.edges[u, v, k]["name"]) for u, v, k in walk]
    return res


R["G4"] = analyse_bridges(V4, E4)
R["G4"].update(V=V4, E=E4, names=NAMES4)

# 1.4.8 Extended graph built from OpenStreetMap data (Overpass API query of all
# highway/railway bridges and island polygons in Riga, December 2026):
# Carriageways, cycle paths and footpaths of one structure count as one crossing.
#  - Ķīpsala: apart from the K. Valdemāra street bridge over Āzene (the "west part" edge
#    of the model), two small street bridges cross Āzene, one bridge carries Balasta
#    dambis and a footbridge crosses Zunds in the north: 4 more edges K–L.
#  - Lucavsala: two Mūkusalas iela bridges lead to Pārdaugava: 2 more edges C–L.
#  - Kundziņsala (new vertex N) has three crossings to the right bank: 3 edges N–R.
V4x = V4 + ["N"]
NAMES4x = dict(NAMES4, N="Kundziņsala")
E4x = E4 + [("L", "K", "Āzene bridge (north)"), ("L", "K", "Āzene bridge (south)"),
            ("L", "K", "Balasta dambis bridge"), ("L", "K", "Zunds footbridge (north)"),
            ("L", "C", "Mūkusalas iela bridge (north)"), ("L", "C", "Mūkusalas iela bridge (south)"),
            ("N", "R", "Kundziņsala south (road + rail)"), ("N", "R", "Kundziņsala middle bridge"),
            ("N", "R", "Tvaika iela overpass")]
R["G4x"] = analyse_bridges(V4x, E4x)
R["G4x"].update(V=V4x, E=E4x, names=NAMES4x)

# 1.4.12 Own extension
ext = {}
# (a) Chinese postman: to come back home the walker repeats the shortest path
#     between the two odd vertices.
G4m = nx.MultiGraph([(u, v) for u, v, _ in E4])
odd = R["G4"]["odd"]
sp = nx.shortest_path(G4m, odd[0], odd[1])
ext["postman"] = dict(odd=odd, dup_path=sp, length=len(E4) + len(sp) - 1)
# (b) Which single closure or new bridge gives an Euler cycle?
changes = []
for i, (u, v, name) in enumerate(E4):            # close one bridge
    E = E4[:i] + E4[i + 1:]
    r = analyse_bridges(V4, E)
    changes.append(("close " + name, r["connected"], r["euler_cycle"], r["euler_path"], r["odd"]))
for u, v in itertools.combinations(V4, 2):       # build one new bridge
    r = analyse_bridges(V4, E4 + [(u, v, "new")])
    changes.append((f"new bridge {u}–{v}", r["connected"], r["euler_cycle"], r["euler_path"], r["odd"]))
ext["changes"] = changes
# (b) example: the planned Northern Crossing as a new L–R bridge
E4n = E4 + [("L", "R", "Northern Crossing (planned)")]
r = analyse_bridges(V4, E4n)
ext["northern"] = dict(deg=r["deg"], cycle=r["euler_cycle"], route=r.get("route"))
# (c) Weighted route inspection; deck lengths in metres, measured on the OSM ways
LEN4 = {"Vanšu (west part)": 240, "Vanšu (east part)": 665, "Akmens": 518,
        "Railway / Rail Baltica": 858, "Dienvidu": 798, "Salu (L–C)": 369,
        "Salu (C–Z)": 224, "Salu (Z–R)": 553}
Gw = nx.MultiGraph()
for u, v, n in E4:
    Gw.add_edge(u, v, name=n, w=LEN4[n])
Gs = nx.Graph()
for u, v, d in Gw.edges(data=True):            # keep the lightest of parallel edges
    if not Gs.has_edge(u, v) or d["w"] < Gs[u][v]["w"]:
        Gs.add_edge(u, v, w=d["w"])
dup = nx.dijkstra_path(Gs, odd[0], odd[1], weight="w")
dup_len = nx.dijkstra_path_length(Gs, odd[0], odd[1], weight="w")
total = sum(LEN4.values())
ext["weighted"] = dict(lengths=LEN4, total=total, dup_path=dup, dup_len=dup_len,
                       closed=total + dup_len)
# (d) Robustness: bridges whose closure alone splits the city
cut_edges = [name for i, (u, v, name) in enumerate(E4)
             if not nx.is_connected(nx.MultiGraph([(a, b) for j, (a, b, _) in enumerate(E4) if j != i]))]
ext["single_cut"] = cut_edges
R["ext"] = ext

if __name__ == "__main__":
    for key in ("G1", "G2", "G3", "G4", "G4x"):
        print("=" * 20, key)
        for k, v in R[key].items():
            if k not in ("V", "E", "names"):
                print(k, ":", v)
    print("=" * 20, "extension")
    for k, v in ext.items():
        print(k, ":", v)
    json.dump(R, open("results.json", "w"), ensure_ascii=False, indent=1, default=str)
