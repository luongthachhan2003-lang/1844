import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from math import radians, sin, cos, sqrt, atan2

# Haversine formula to calculate distance between two points (lat, lon) in km
def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0  # Earth radius in km
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return round(R * c, 1)

# Real coordinates (lat, lon) for selected stations from TfL/Doogal data
coords = {
    "Baker Street": (51.5231, -0.1580),
    "Regent's Park": (51.5208, -0.1557),
    "Oxford Circus": (51.5150, -0.1419),
    "Piccadilly Circus": (51.5101, -0.1346),
    "Charing Cross": (51.5084, -0.1248),
    "Embankment": (51.5065, -0.1213),
    "Westminster": (51.5014, -0.1419),
    "Green Park": (51.5081, -0.1399),
    "Leicester Square": (51.5111, -0.1280),
    "Covent Garden": (51.5126, -0.1240),
    "Holborn": (51.5174, -0.1205),
    "Russell Square": (51.5183, -0.1270),
    "King's Cross St. Pancras": (51.5319, -0.1231),
    "Warren Street": (51.5194, -0.1387),
    "Goodge Street": (51.5180, -0.1330),
    "Tottenham Court Road": (51.5174, -0.1306),
    "Bond Street": (51.5148, -0.1510),
    "Marble Arch": (51.5134, -0.1584),
    "Lancaster Gate": (51.5133, -0.1707),
    "Paddington": (51.5156, -0.1764),
    "Victoria": (51.4945, -0.1430),
    "Pimlico": (51.4903, -0.1370),
    "Vauxhall": (51.4819, -0.1241),
    "Stockwell": (51.4719, -0.1225),
    "Kennington": (51.4915, -0.1147)
}

# Create graph
G = nx.Graph()

# Add all stations
stations = list(coords.keys())
G.add_nodes_from(stations)

# Define real edges for 5 lines (only adjacent on same line), with colors
edges = []

# Override some distances with custom values
custom_distances = {
    ("Embankment", "Westminster"): 0.5,
    ("Westminster", "Kennington"): 1.5,
    ("Pimlico", "Vauxhall"): 0.5
}

# Bakerloo (brown) - 7 stations
bakerloo_stations = ["Baker Street", "Regent's Park", "Oxford Circus", "Piccadilly Circus", "Charing Cross", "Embankment", "Westminster"]
for i in range(len(bakerloo_stations) - 1):
    u, v = bakerloo_stations[i], bakerloo_stations[i+1]
    # Use custom distance if available, otherwise calculate using haversine
    if (u, v) in custom_distances:
        dist = custom_distances[(u, v)]
    elif (v, u) in custom_distances:
        dist = custom_distances[(v, u)]
    else:
        dist = haversine(coords[u][0], coords[u][1], coords[v][0], coords[v][1])
    edges.append((u, v, {"weight": dist, "color": "brown", "line": "Bakerloo"}))

# Piccadilly (blue) - 7 stations
piccadilly_stations = ["Green Park", "Piccadilly Circus", "Leicester Square", "Covent Garden", "Holborn", "Russell Square", "King's Cross St. Pancras"]
for i in range(len(piccadilly_stations) - 1):
    u, v = piccadilly_stations[i], piccadilly_stations[i+1]
    dist = haversine(coords[u][0], coords[u][1], coords[v][0], coords[v][1])
    edges.append((u, v, {"weight": dist, "color": "blue", "line": "Piccadilly"}))

# Northern (black) - 8 stations
northern_stations = ["Warren Street", "Goodge Street", "Tottenham Court Road", "Leicester Square", "Charing Cross", "Embankment", "Westminster", "Kennington"]
for i in range(len(northern_stations) - 1):
    u, v = northern_stations[i], northern_stations[i+1]
    # Use custom distance if available, otherwise calculate using haversine
    if (u, v) in custom_distances:
        dist = custom_distances[(u, v)]
    elif (v, u) in custom_distances:
        dist = custom_distances[(v, u)]
    else:
        dist = haversine(coords[u][0], coords[u][1], coords[v][0], coords[v][1])
    edges.append((u, v, {"weight": dist, "color": "black", "line": "Northern"}))

# Central (red) - 6 stations
central_stations = ["Tottenham Court Road", "Oxford Circus", "Bond Street", "Marble Arch", "Lancaster Gate", "Paddington"]
for i in range(len(central_stations) - 1):
    u, v = central_stations[i], central_stations[i+1]
    dist = haversine(coords[u][0], coords[u][1], coords[v][0], coords[v][1])
    edges.append((u, v, {"weight": dist, "color": "red", "line": "Central"}))

# Victoria (green) - 7 stations
victoria_stations = ["Warren Street", "Oxford Circus", "Green Park", "Victoria", "Pimlico", "Vauxhall", "Stockwell"]
for i in range(len(victoria_stations) - 1):
    u, v = victoria_stations[i], victoria_stations[i+1]
    # Use custom distance if available, otherwise calculate using haversine
    if (u, v) in custom_distances:
        dist = custom_distances[(u, v)]
    elif (v, u) in custom_distances:
        dist = custom_distances[(v, u)]
    else:
        dist = haversine(coords[u][0], coords[u][1], coords[v][0], coords[v][1])
    edges.append((u, v, {"weight": dist, "color": "green", "line": "Victoria"}))

# Add direct connection Westminster-Kennington
edges.append(("Westminster", "Kennington", {"weight": custom_distances[("Westminster", "Kennington")], "color": "black", "line": "Northern"}))

G.add_edges_from(edges)

# Schematic positions (adjusted to mimic tube map layout)
pos = {
    "Baker Street": (-1.5, 5.6),
    "Regent's Park": (-0.95, 5.8),
    "Oxford Circus": (-0.8, 3.8),
    "Piccadilly Circus": (-0.2, 2.9),
    "Charing Cross": (0.6, 2.7),
    "Embankment": (1.1, 2.6),
    "Westminster": (1.2, 1.5),
    "Green Park": (-0.6, 2.35),
    "Leicester Square": (0.5, 3.3),
    "Covent Garden": (1, 3.8),
    "Holborn": (1.2, 4.5),
    "Russell Square": (1.2, 5.2),
    "King's Cross St. Pancras": (1.4, 6),
    "Warren Street": (-0.5, 6),
    "Goodge Street": (0.1, 5.1),
    "Tottenham Court Road": (0.35, 4.5),
    "Bond Street": (-1.5, 3),
    "Marble Arch": (-2, 2.5),
    "Lancaster Gate": (-2.5, 2),
    "Paddington": (-2.7, 3.2),
    "Victoria": (-0.3, 0.4),
    "Pimlico": (0.4, 0.02),
    "Vauxhall": (0.95, -0.4),
    "Stockwell": (1.15, -2.7),
    "Kennington": (1.8, 0.3)
}

# Draw nodes
nx.draw_networkx_nodes(G, pos, node_color="lightgray", node_size=300)

# Draw edges with colors
edge_colors = [data["color"] for u, v, data in G.edges(data=True)]
nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=2)

# Draw edge labels (distances)
edge_labels = {(u, v): data["weight"] for u, v, data in G.edges(data=True)}
# Use label_pos to control label placement, disable rotation, and give labels a light background
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels,
    font_size=8,
    label_pos=0.5,
    rotate=False,
    bbox=dict(facecolor='white', edgecolor='none', alpha=0.7),
)

# Draw node labels (shortened for clarity)
short_labels = {k: k.split()[-1] if len(k.split()) > 2 else k for k in stations}  # e.g., "King's Cross" -> "Pancras"
nx.draw_networkx_labels(G, pos, labels=short_labels, font_size=8)

# Legend (key)
from matplotlib.lines import Line2D
legend_elements = [
    Line2D([0], [0], color="brown", lw=2, label="Bakerloo"),
    Line2D([0], [0], color="blue", lw=2, label="Piccadilly"),
    Line2D([0], [0], color="black", lw=2, label="Northern"),
    Line2D([0], [0], color="red", lw=2, label="Central"),
    Line2D([0], [0], color="green", lw=2, label="Victoria")
]
plt.legend(handles=legend_elements, loc="upper right", bbox_to_anchor=(1.15, 1))

plt.axis("off")
plt.title("Expanded London Transport Network (Real Data)")
plt.margins(0.15)
plt.tight_layout()
plt.show()