# Lab 1. Graphs

Variant: 7

Representation of undirected and directed graphs by adjacency and incidence matrices, degrees, the Handshaking Lemma, spectrum and invariants (G1, G2), distances, eccentricities and centralities of a weighted graph (G3), and the Riga Bridges Problem with an extension built from OpenStreetMap data (G4).

| File | What it does |
|---|---|
| `lab1_graphs.py` | All calculations (NumPy, NetworkX). Prints the results and saves them to `results.json`. |
| `lab1_figures.py` | Draws the graphs into `fig/`. |
| `geo_osm.py` | Georeference of the OpenStreetMap view and coordinates of the land areas and bridges. |
| `overpass_query.txt` | Overpass API query used to download the bridges and islands of Riga. |
| `fig/osm_riga_z13.jpg` | OpenStreetMap view of Riga at zoom 13, background of the map figure. © OpenStreetMap contributors |

## Run

From this folder:

```
python lab1_graphs.py
python lab1_figures.py
```
