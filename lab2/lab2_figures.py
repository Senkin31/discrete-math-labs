"""Figures for Lab 2, drawn with Matplotlib."""
import json
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

NODE = "#1f3b57"; EDGE = "#555555"; TREE = "#2e6fb5"; ACC = "#c0392b"
g5 = json.load(open("g5_results.json"))
lv = json.load(open("latvia_results.json", encoding="utf-8"))
osm = json.load(open("latvia_osm.json", encoding="utf-8"))


def save(fig, name):
    fig.savefig(f"fig/{name}.png", dpi=200, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


# G5: positions as in the picture of the variant (x to the right, y up)
POS = {"Seattle": (65, 125), "Minneapolis": (315, 140), "Chicago": (412, 157), "Boston": (600, 118),
       "New York": (577, 203), "Washington DC": (502, 240), "Denver": (242, 256),
       "San Francisco": (82, 268), "Las Vegas": (156, 288), "Los Angeles": (106, 343),
       "Dallas": (321, 327), "Miami": (507, 388)}
POS = {c: (x, -y) for c, (x, y) in POS.items()}
SHORT = {"San Francisco": "San\nFrancisco", "Los Angeles": "Los\nAngeles", "Las Vegas": "Las\nVegas",
         "Washington DC": "Wash.\nDC", "New York": "New\nYork", "Minneapolis": "Minne-\napolis"}
NUM = {c: k + 1 for k, c in enumerate(g5["cities"])}
R = 24
LOFF = {"Washington DC": (6, -36), "Las Vegas": (4, -38), "Los Angeles": (22, -26)}


def g5_figure(name, tree=None, path=None, dist=None):
    fig, ax = plt.subplots(figsize=(9, 5.6))
    tree = {frozenset(e[:2]) for e in tree} if tree else set()
    pe = {frozenset(p) for p in zip(path, path[1:])} if path else set()
    for a, b, w in g5["roads"]:
        (x1, y1), (x2, y2) = POS[a], POS[b]
        k = frozenset((a, b))
        col, lw = (ACC, 4) if k in pe else (TREE, 2.6) if k in tree else (EDGE, 1.2)
        if tree and k not in tree:
            col = "#9a9a9a"
        ax.plot([x1, x2], [y1, y2], color=col, lw=lw, zorder=1, solid_capstyle="round")
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my, str(w), fontsize=8, ha="center", va="center", zorder=2,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"))
    for c, (x, y) in POS.items():
        hi = path and c in (path[0], path[-1])
        ax.add_patch(Circle((x, y), R, fc=ACC if hi else NODE, ec="white", lw=1.5, zorder=3))
        ax.text(x, y + 5, SHORT.get(c, c), color="white", ha="center", va="center", fontsize=6.3,
                fontweight="bold", zorder=4, linespacing=0.9)
        ax.text(x, y - 13, str(NUM[c]), color="#ffd36b", ha="center", va="center", fontsize=7,
                fontweight="bold", zorder=4)
        if dist:
            L = dist[NUM[c] - 1]
            ox, oy = LOFF.get(c, (20, 24))
            ax.text(x + ox, y + oy, f"L={L}", fontsize=8, color=ACC if hi else "black", zorder=5,
                    fontweight="bold", bbox=dict(boxstyle="round,pad=0.12", fc="#fff6d8", ec="#d4b44a", lw=0.6))
    ax.set_xlim(25, 650); ax.set_ylim(-420, -85); ax.set_aspect("equal"); ax.axis("off")
    save(fig, name)


g5_figure("g5_graph")
g5_figure("g5_tree", tree=g5["tree"], path=g5["path"], dist=g5["L"])

# Latvia on the OpenStreetMap screenshot (zoom 8, georeferenced by the pixel origin of the page)
mp = osm["map"]; WORLD = 256 * 2 ** mp["zoom"]; SC = mp["screenshot"][0] / mp["viewport"][0]


def to_px(lat, lon):
    X = (lon + 180) / 360 * WORLD
    phi = math.radians(lat)
    Y = (1 - math.log(math.tan(phi) + 1 / math.cos(phi)) / math.pi) / 2 * WORLD
    return (X - mp["X0"]) * SC, (Y - mp["Y0"]) * SC


img = plt.imread("fig/osm_latvia_z8.jpg")
X0, Y0, X1, Y1 = 0, 30, 1280, 720
LBL = {"Jūrmala": (-8, -14, "right"), "Rīga": (10, -14, "left"), "Ogre": (8, 14, "left"),
       "Sigulda": (-10, -12, "right"), "Jelgava": (14, 0, "left"), "Dobele": (0, 22, "center"),
       "Liepāja": (10, 16, "left"), "Ventspils": (10, -12, "left"), "Talsi": (8, -12, "left"),
       "Daugavpils": (14, 0, "left"), "Rēzekne": (0, -20, "center"), "Madona": (10, -12, "left"),
       "Aizkraukle": (-10, 16, "right"), "Jēkabpils": (10, 16, "left"), "Bauska": (10, 14, "left"),
       "Valmiera": (10, -10, "left"), "Cēsis": (10, 12, "left"), "Saldus": (-6, 22, "right"),
       "Kuldīga": (10, -12, "left"), "Tukums": (0, 20, "center")}
FRAC = {("Madona", "Rēzekne"): 0.3, ("Jēkabpils", "Rēzekne"): 0.35, ("Jūrmala", "Tukums"): 0.3, ("Saldus", "Dobele"): 0.7, ("Dobele", "Jelgava"): 0.45}


def latvia_figure(name, path=None, dist=None):
    fig, ax = plt.subplots(figsize=(10, 10 * (Y1 - Y0) / (X1 - X0)))
    ax.imshow(img[Y0:Y1, X0:X1], extent=(X0, X1, Y1, Y0), alpha=0.5)
    pe = {frozenset(p) for p in zip(path, path[1:])} if path else set()
    for a, b, w, geo in osm["roads"]:
        pts = [to_px(*p) for p in geo]
        on = frozenset((a, b)) in pe
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=ACC if on else NODE,
                lw=4 if on else 2, alpha=0.95, zorder=2 if on else 1, solid_capstyle="round")
        mx, my = pts[int(len(pts) * FRAC.get((a, b), 0.5))]
        ax.text(mx, my, f"{w:g}", fontsize=7, ha="center", va="center", zorder=3,
                color=ACC if on else "black", fontweight="bold" if on else "normal",
                bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.85))
    for k, c in enumerate(lv["cities"]):
        x, y = to_px(*lv["coords"][c])
        hi = path and c in (path[0], path[-1])
        ax.add_patch(Circle((x, y), 12, fc=ACC if hi else NODE, ec="white", lw=1.4, zorder=4))
        ax.text(x, y, str(k + 1), color="white", ha="center", va="center", fontsize=7,
                fontweight="bold", zorder=5)
        dx, dy, ha = LBL[c]
        txt = c + (f" ({dist[k]:g})" if dist else "")
        ax.text(x + dx, y + dy, txt, fontsize=8, ha=ha, va="center", zorder=5,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
    ax.text(X0 + 5, Y1 - 8, "Map: © OpenStreetMap contributors", ha="left", fontsize=7,
            bbox=dict(fc="white", ec="none", alpha=0.8))
    ax.set_xlim(X0, X1); ax.set_ylim(Y1, Y0); ax.axis("off")
    save(fig, name)


latvia_figure("latvia_graph")
latvia_figure("latvia_path", path=lv["path"], dist=lv["L"])
print("figures saved")
