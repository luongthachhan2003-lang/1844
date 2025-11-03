import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from math import radians, sin, cos, sqrt, atan2

# Haversine formula to calculate distance between two points (lat, lon) in km
def haversine(lat1, lon1, lat2, lon2):
    """Return distance in km between two (lat, lon) points."""
    R = 6371.0
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return round(R * c, 1)

# Real coordinates (lat, lon) for selected stations from TfL/Doogal data
coords = {
    "Baker Street": (51.5231, -0.1580), "Regent's Park": (51.5208, -0.1557),
    "Oxford Circus": (51.5150, -0.1419), "Piccadilly Circus": (51.5101, -0.1346),
    "Charing Cross": (51.5084, -0.1248), "Embankment": (51.5065, -0.1213),
    "Westminster": (51.5014, -0.1419), "Green Park": (51.5081, -0.1399),
    "Leicester Square": (51.5111, -0.1280), "Covent Garden": (51.5126, -0.1240),
    "Holborn": (51.5174, -0.1205), "Russell Square": (51.5183, -0.1270),
    "King's Cross St. Pancras": (51.5319, -0.1231), "Warren Street": (51.5194, -0.1387),
    "Goodge Street": (51.5180, -0.1330), "Tottenham Court Road": (51.5174, -0.1306),
    "Bond Street": (51.5148, -0.1510), "Marble Arch": (51.5134, -0.1584),
    "Lancaster Gate": (51.5133, -0.1707), "Paddington": (51.5156, -0.1764),
    "Victoria": (51.4945, -0.1430), "Pimlico": (51.4903, -0.1370),
    "Vauxhall": (51.4819, -0.1241), "Stockwell": (51.4719, -0.1225),
    "Kennington": (51.4915, -0.1147)
}

# Create graph
G = nx.Graph()

custom_distances = {
    ("Embankment", "Westminster"): 0.5,
    ("Westminster", "Kennington"): 1.5,
    ("Pimlico", "Vauxhall"): 0.5
}

lines = {
    "Bakerloo": ["Baker Street", "Regent's Park", "Oxford Circus", "Piccadilly Circus",
                 "Charing Cross", "Embankment", "Westminster"],
    "Piccadilly": ["Green Park", "Piccadilly Circus", "Leicester Square", "Covent Garden",
                   "Holborn", "Russell Square", "King's Cross St. Pancras"],
    "Northern": ["Warren Street", "Goodge Street", "Tottenham Court Road", "Leicester Square",
                 "Charing Cross", "Embankment", "Westminster", "Kennington"],
    "Central": ["Tottenham Court Road", "Oxford Circus", "Bond Street",
                "Marble Arch", "Lancaster Gate", "Paddington"],
    "Victoria": ["Warren Street", "Oxford Circus", "Green Park", "Victoria",
                 "Pimlico", "Vauxhall", "Stockwell"]
}

edges = []
for stations in lines.values():
    for i in range(len(stations) - 1):
        u, v = stations[i], stations[i + 1]
        key = (u, v) if (u, v) in custom_distances else (v, u)
        dist = custom_distances[key] if key in custom_distances else haversine(*coords[u], *coords[v])
        edges.append((u, v, {"weight": dist}))

# Ensure Westminster–Kennington is included
edges.append(("Westminster", "Kennington", {"weight": 1.5}))
G.add_edges_from(edges)

# ==============================
# 4. EXTRACT STATISTICS
# ==============================
distances = [data["weight"] for u, v, data in G.edges(data=True)]

total_length = sum(distances)
avg_distance = np.mean(distances)
std_distance = np.std(distances)

# ==============================
# 5. PRINT RESULTS
# ==============================
print("=" * 60)
print("TASK 3: NETWORK STATISTICS")
print("=" * 60)
print(f"Total length of the transport network:     {total_length:.1f} km")
print(f"Average distance between stations:         {avg_distance:.2f} km")
print(f"Standard deviation of distances:           {std_distance:.2f} km")
print(f"\nNumber of stations:                        {G.number_of_nodes()}")
print(f"Number of connections:                     {G.number_of_edges()}")

# ==============================
# 6. HISTOGRAM OF DISTANCES
# ==============================
plt.figure(figsize=(10, 6))
plt.hist(distances, bins=15, color='skyblue', edgecolor='black', alpha=0.8)
plt.title("Distribution of Distances Between Stations", fontsize=14, pad=15)
plt.xlabel("Distance (km)")
plt.ylabel("Number of Connections")
plt.axvline(avg_distance, color='red', linestyle='--', linewidth=2,
            label=f'Average: {avg_distance:.2f} km')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()