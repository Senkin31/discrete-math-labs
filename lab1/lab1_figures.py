"""Figures for Lab 1, drawn with Matplotlib."""
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Polygon
import networkx as nx
from lab1_graphs import V1, E1, V2, E2, E3, V4, E4, V4x, E4x, NAMES4x, R

NODE = "#1f3b57"; EDGE = "#333333"; ACC = "#c0392b"


def draw(ax, pos, edges, directed=False, labels=None, node_r=0.045, edge_labels=None,
         colors=None, loop_dir=None, lw=1.6, label_size=13, el_size=9, label_t=0.5):
    groups = defaultdict(list)
    for k, (u, v) in enumerate(edges):
        groups[frozenset((u, v))].append(k)
    for key, ks in groups.items():
        for j, k in enumerate(ks):
            u, v = edges[k]
            col = colors[k] if colors else EDGE
            if u == v:                                   # loop
                dx, dy = (loop_dir or {}).get(u, (-1, 1))
                nrm = (dx * dx + dy * dy) ** 0.5; dx, dy = dx / nrm, dy / nrm
                x, y = pos[u]; r = node_r * 1.3
                c = (x + dx * (node_r + r * 0.8), y + dy * (node_r + r * 0.8))
                ax.add_patch(Circle(c, r, fill=False, ec=col, lw=lw, zorder=1))
                if directed:                              # arrow head on the far side
                    px, py = c[0] + dx * r, c[1] + dy * r
                    tx, ty = -dy, dx
                    ax.annotate("", xy=(px + tx * 0.01, py + ty * 0.01), xytext=(px - tx * 0.01, py - ty * 0.01),
                                arrowprops=dict(arrowstyle="-|>", color=col, lw=lw, mutation_scale=16))
                if edge_labels:
                    ax.text(c[0] + dx * r * 2.3, c[1] + dy * r * 2.3, edge_labels[k], ha="center",
                            va="center", fontsize=el_size)
                continue
            n = len(ks)
            rad = 0 if n == 1 else 0.35 - 0.7 * j / (n - 1)
            # keep curvature sign independent of the direction of the arc
            if (u, v) != tuple(sorted((u, v), key=str)):
                rad = -rad
            p = FancyArrowPatch(pos[u], pos[v], connectionstyle=f"arc3,rad={rad}",
                                arrowstyle="-|>" if directed else "-", mutation_scale=16,
                                color=col, lw=lw, shrinkA=node_r * 260 if directed else 0, shrinkB=node_r * 260 if directed else 0, zorder=1)
            ax.add_patch(p)
            if edge_labels:                               # label at parameter t on the curve
                (x1, y1), (x2, y2) = pos[u], pos[v]
                dx, dy = x2 - x1, y2 - y1
                cx, cy = (x1 + x2) / 2 + rad * dy, (y1 + y2) / 2 - rad * dx
                t = label_t
                lx = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2
                ly = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2
                ax.text(lx, ly, edge_labels[k], ha="center", va="center", fontsize=el_size,
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"), zorder=2)
    for v, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), node_r, color=NODE, zorder=3))
        ax.text(x, y, str(labels[v] if labels else v), color="white", ha="center",
                va="center", fontsize=label_size, zorder=4, fontweight="bold")
    ax.set_aspect("equal"); ax.axis("off")


def save(fig, name):
    fig.savefig(f"fig/{name}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


# G1
pos1 = {"a": (0, 1), "b": (1, 1), "c": (0, 0), "d": (1, 0), "e": (0.5, 0.5)}
fig, ax = plt.subplots(figsize=(4.5, 4.5)); draw(ax, pos1, E1, edge_labels=[f"e{k+1}" for k in range(len(E1))]); ax.set_xlim(-.15, 1.15); ax.set_ylim(-.15, 1.15)
save(fig, "g1")

# G2
pos2 = {"a": (0, 1), "b": (1, 1), "c": (0, 0), "d": (1, 0)}
fig, ax = plt.subplots(figsize=(4, 4))
draw(ax, pos2, E2, directed=True, loop_dir={"a": (-1, 1), "d": (1, -1)}, edge_labels=[f"e{k+1}" for k in range(len(E2))], label_t=0.35)
ax.set_xlim(-.4, 1.4); ax.set_ylim(-.4, 1.4); save(fig, "g2")

# G3
pos3 = {1: (0, 1), 2: (1, 1), 3: (2.3, 1), 4: (2.3, 0), 5: (0.4, 0)}
fig, ax = plt.subplots(figsize=(5.5, 2.8))
draw(ax, pos3, [(u, v) for u, v, _ in E3], edge_labels=[str(w) for *_, w in E3], node_r=0.09,
     el_size=12)
ax.set_xlim(-.2, 2.5); ax.set_ylim(-.2, 1.2); save(fig, "g3")


def river(ax, xs=(0.42, 0.58), y0=-0.15, y1=1.2):
    ax.add_patch(Polygon([(xs[0], y0), (xs[1] - 0.04, y0), (xs[1] + .02, y1), (xs[0] + .04, y1)],
                         closed=True, fc="#d6eaf8", ec="none", zorder=0))
    ax.text(0.47, 0.12, "Daugava", color="#2e86c1", ha="center", style="italic", fontsize=10)


# G4 schematic (1.4.1 / 1.4.10)
pos4 = {"K": (0.5, 1.0), "L": (0.0, 0.55), "R": (1.0, 0.55), "C": (0.2, 0.0), "Z": (0.8, 0.0)}
names = [n for *_, n in E4]
fig, ax = plt.subplots(figsize=(7, 5)); river(ax)
draw(ax, pos4, [(u, v) for u, v, _ in E4], edge_labels=names, node_r=0.04, el_size=8)
for v, t in [("K", "Ķīpsala"), ("L", "Pārdaugava\n(left bank)"), ("R", "Right bank\n(centre)"),
             ("C", "Lucavsala"), ("Z", "Zaķusala")]:
    x, y = pos4[v]
    if v == "K":
        ax.text(x + 0.06, y + 0.02, t, fontsize=9, ha="left", va="bottom")
    else:
        ax.text(x + (0.07 if v != "L" else -0.07), y - 0.07, t, fontsize=9,
                ha="left" if v != "L" else "right", va="top")
ax.set_xlim(-.35, 1.35); ax.set_ylim(-.2, 1.15); save(fig, "g4")

# Euler path on G4 (1.4.7): numbered crossings
route = R["G4"]["route"]
order = {}
for i, (u, v, name) in enumerate(route, 1):
    order[name] = i
fig, ax = plt.subplots(figsize=(7, 5)); river(ax)
draw(ax, pos4, [(u, v) for u, v, _ in E4], edge_labels=[f"{order[n]}" for n in names],
     node_r=0.04, el_size=11, colors=[ACC] * len(E4))
ax.text(0, 1.1, "Start: L", fontsize=11, color=ACC); ax.text(0.85, 1.1, "End: R", fontsize=11, color=ACC)
ax.set_xlim(-.35, 1.35); ax.set_ylim(-.2, 1.15); save(fig, "g4_euler")

# Extended graph (1.4.8): schematic
SHORT = {"Vanšu (west part)": "Valdemāra/Āzene", "Vanšu (east part)": "Vanšu",
         "Railway / Rail Baltica": "Railway", "Āzene bridge (north)": "Āzene N",
         "Āzene bridge (south)": "Āzene S", "Balasta dambis bridge": "Balasta d.",
         "Zunds footbridge (north)": "Zunds footbr.", "Mūkusalas iela bridge (north)": "Mūkusalas N",
         "Mūkusalas iela bridge (south)": "Mūkusalas S", "Kundziņsala south (road + rail)": "south",
         "Kundziņsala middle bridge": "middle", "Tvaika iela overpass": "Tvaika"}
pos4x = dict(pos4, N=(1.25, 1.05))
names_x = [SHORT.get(n, n) for *_, n in E4x]
fig, ax = plt.subplots(figsize=(9, 6.2)); river(ax)
cols = [EDGE] * len(E4) + ["#1e8449"] * (len(E4x) - len(E4))
draw(ax, pos4x, [(u, v) for u, v, _ in E4x], edge_labels=names_x, node_r=0.04, el_size=7,
     colors=cols)
ax.text(1.31, 1.05, "Kundziņsala", fontsize=9, va="center")
ax.set_xlim(-.35, 1.55); ax.set_ylim(-.2, 1.15); save(fig, "g4x")

# 1.4.11: extended graph on an OpenStreetMap background (real bridge positions)
from geo_osm import to_px, VERT, BRIDGE
VIA = {"Dienvidu": [(56.9140, 24.1390)]}     # left-bank end of Dienvidu bridge
img = plt.imread("fig/osm_riga_z13.jpg")
X0, Y0, X1, Y1 = 170, 90, 889, 1180                     # crop of the screenshot (pixels)
fig, ax = plt.subplots(figsize=(7.2, 7.2 * (Y1 - Y0) / (X1 - X0)))
ax.imshow(img[Y0:Y1, X0:X1], extent=(X0, X1, Y1, Y0), alpha=0.55)
deg = dict(zip(V4x, R["G4x"]["deg"]))
new_names = {n for *_, n in E4x[len(E4):]}
for u, v, n in E4x:
    p0, p2, m = to_px(*VERT[u]), to_px(*VERT[v]), to_px(*BRIDGE[n])
    pts = [p0] + [to_px(*q) for q in (VIA.get(n, []) if u == "L" else [])] + [m, p2]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]          # land – bridge – land
    ax.plot(xs, ys, color="#1e8449" if n in new_names else "#1f3b57", lw=2.2, alpha=0.9)
    ax.plot(*m, "o", ms=4, color="white", mec="black", mew=0.8, zorder=4)
for v, (la, lo) in VERT.items():
    x, y = to_px(la, lo)
    ax.scatter(x, y, s=180 + 25 * deg[v], color=ACC if deg[v] % 2 else NODE, zorder=5,
               edgecolors="white", linewidths=1.5)
    ax.text(x, y, v, color="white", ha="center", va="center", fontsize=10, fontweight="bold", zorder=6)
    left = v in ("L",)
    ax.text(x + 16, y + (-30 if left else -10), f"{NAMES4x[v]} (deg {deg[v]})", fontsize=8, zorder=6,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))
ax.text(X1 - 5, Y1 - 8, "© OpenStreetMap contributors", ha="right", fontsize=7,
        bbox=dict(fc="white", ec="none", alpha=0.8))
ax.set_xlim(X0, X1); ax.set_ylim(Y1, Y0); ax.axis("off")
save(fig, "g4x_geo")
print("figures saved")
