import geopandas as gpd
import matplotlib.pyplot as plt

# Read datasets
wards = gpd.read_file(
    "data/processed/wards.gpkg",
    layer="wards"
).to_crs(epsg=32642)

facilities = gpd.read_file(
    "data/processed/facilities.gpkg",
    layer="facilities"
).to_crs(epsg=32642)

# Create and dissolve 2 km buffers
buffers = facilities.geometry.buffer(2000)
coverage = gpd.GeoDataFrame(
    geometry=buffers,
    crs=facilities.crs
).dissolve()

# Create map
fig, ax = plt.subplots(figsize=(12, 10))

# Ward boundaries
wards.boundary.plot(
    ax=ax,
    color="#333333",
    linewidth=0.8,
    label="Ward boundaries"
)

# Facility coverage
coverage.plot(
    ax=ax,
    color="#66C2A5",
    alpha=0.35,
    edgecolor="#238B70",
    label="2 km coverage"
)

# Facility points
facilities.plot(
    ax=ax,
    color="#D7191C",
    markersize=35,
    edgecolor="white",
    linewidth=0.7,
    label="Facilities"
)

# Map layout
ax.set_title(
    "GADAI FACILITY DISTRIBUTION & 2 KM COVERAGE",
    fontsize=15,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Easting (metres)")
ax.set_ylabel("Northing (metres)")
ax.legend(loc="lower right")
ax.set_aspect("equal")
ax.grid(alpha=0.2, linestyle="--")

plt.tight_layout()

# Export PNG
plt.savefig(
    "month-03/week-11/gadai_coverage_map.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Map exported successfully!")
