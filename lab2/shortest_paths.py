"""Shortest path algorithms used in Lab 2 (all in NumPy, as in the Mathcad example of the course).

M is the distance matrix: M[i][j] is the length of the arc i -> j and inf means there is no arc.
A two-way road is two arcs i -> j and j -> i of the same length, so its matrix is symmetric.
"""
import numpy as np

INF = np.inf


def distance_matrix(n, edges, directed=False):
    """edges: (i, j, w) with vertices numbered from 0."""
    M = np.full((n, n), INF)
    np.fill_diagonal(M, 0)
    for i, j, w in edges:
        M[i, j] = min(M[i, j], w)
        if not directed:
            M[j, i] = min(M[j, i], w)
    return M


def dijkstra(M, s=0):
    """Dijkstra's algorithm in the form of the function D(M) of the course.

    L[i] - shortest distance found so far from s to i, T[i] - vertex before i on that path,
    p[i] = 1 when vertex i is already passed. Returns L, T and the list of steps
    (chosen vertex u and a copy of L after the relaxations of that step)."""
    n = len(M)
    L = np.full(n, INF); L[s] = 0
    T = np.full(n, -1)
    p = np.zeros(n, dtype=int)
    steps = []
    for _ in range(n):
        free = np.where(p == 0)[0]
        u = free[np.argmin(L[free])]                 # nearest vertex not passed yet
        if L[u] == INF:
            break                                    # the rest cannot be reached
        updated = []
        for i in range(n):
            if p[i] == 0 and i != u and M[u, i] < INF and L[u] + M[u, i] < L[i]:
                L[i] = L[u] + M[u, i]
                T[i] = u
                updated.append(i)
        p[u] = 1
        steps.append((u, L.copy(), updated))
    return L, T, steps


def route(T, t):
    """Shortest path to t: go back along T and reverse, like route(D) of the course."""
    path = [t]
    while T[path[-1]] != -1:
        path.append(T[path[-1]])
    return path[::-1]


def bellman_ford(M, s=0):
    """Second method: relax every arc n - 1 times (stops early when nothing changes)."""
    n = len(M)
    arcs = [(i, j, M[i, j]) for i in range(n) for j in range(n) if i != j and M[i, j] < INF]
    L = np.full(n, INF); L[s] = 0
    T = np.full(n, -1)
    rounds = 0
    for _ in range(n - 1):
        rounds += 1
        changed = False
        for i, j, w in arcs:
            if L[i] + w < L[j]:
                L[j] = L[i] + w; T[j] = i; changed = True
        if not changed:
            break
    return L, T, rounds


def floyd_warshall(M):
    D = M.copy()
    for k in range(len(D)):
        D = np.minimum(D, D[:, [k]] + D[[k], :])
    return D
