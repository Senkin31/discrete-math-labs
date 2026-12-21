"""Pixel positions on the OpenStreetMap screenshot (zoom 13) and OSM coordinates of the land areas and bridges.

The screenshot is georeferenced by one tile: at zoom 13, tile (4644, 2511) has its top-left corner
at viewport pixel (299, 557); the screenshot is the 900-pixel-wide viewport scaled to 889 pixels.
"""
import math
Z = 13; W = 256 * 2 ** Z
TILE_X, TILE_Y, VX, VY = 4644, 2511, 299, 557          # tile (x, y) top-left in the viewport
S = 889 / 900                                           # screenshot / viewport scale


def to_px(lat, lon):
    X = (lon + 180) / 360 * W
    phi = math.radians(lat)
    Y = (1 - math.log(math.tan(phi) + 1 / math.cos(phi)) / math.pi) / 2 * W
    return ((X - TILE_X * 256 + VX) * S, (Y - TILE_Y * 256 + VY) * S)


# vertices: islands at the centroids of their OSM polygons, banks at chosen points (Torņakalns, city centre)
VERT = {"L": (56.9290, 24.0860), "R": (56.9530, 24.1250), "K": (56.9559, 24.0824),
        "C": (56.9244, 24.1186), "Z": (56.9304, 24.1243), "N": (57.0090, 24.1030)}
# mid-points of the bridge ways in OSM; on the map every edge passes through its bridge
BRIDGE = {"Vanšu (west part)": (56.9483, 24.0805), "Vanšu (east part)": (56.9514, 24.0968),
          "Akmens": (56.9445, 24.1010), "Railway / Rail Baltica": (56.9415, 24.1051),
          "Dienvidu": (56.9158, 24.1572), "Salu (L–C)": (56.9255, 24.1084),
          "Salu (C–Z)": (56.9311, 24.1173), "Salu (Z–R)": (56.9352, 24.1239),
          "Āzene bridge (north)": (56.9488, 24.0804), "Āzene bridge (south)": (56.9480, 24.0815),
          "Balasta dambis bridge": (56.9460, 24.0855), "Zunds footbridge (north)": (56.9577, 24.0767),
          "Mūkusalas iela bridge (north)": (56.9261, 24.1079), "Mūkusalas iela bridge (south)": (56.9237, 24.1087),
          "Kundziņsala south (road + rail)": (56.9904, 24.1005), "Kundziņsala middle bridge": (56.9999, 24.1132),
          "Tvaika iela overpass": (57.0058, 24.1160)}
