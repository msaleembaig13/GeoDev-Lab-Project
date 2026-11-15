import geopandas as gpd
import matplotlib.pyplot as plt

# Load GIS layers
wards = gpd.read_file(
    "data/processed/wards.gpkg",
    layer="wards"
)

facilities = gpd.read_file(
    "data/processed/facilities.gpkg",
    layer="facilities"
)

# Match coordinate reference systems
facilities = facilities.to_crs(wards.crs)

# Create map
fig, ax = plt.subplots(figsize=(8, 10))

# Plot ward polygons
wards.plot(
    ax=ax,
    facecolor="#87969A",
    edgecolor="#30383A",
    linewidth=0.5,
    zorder=1
)

# Plot health facility points
facilities.plot(
    ax=ax,
    color="#E64B45",
    edgecolor="#222222",
    linewidth=0.5,
    markersize=20,
    marker="o",
    zorder=2
)

# Set map extent to ward boundaries
xmin, ymin, xmax, ymax = wards.total_bounds
xpad = (xmax - xmin) * 0.05
ypad = (ymax - ymin) * 0.05

ax.set_xlim(xmin - xpad, xmax + xpad)
ax.set_ylim(ymin - ypad, ymax + ypad)

# Map title
ax.set_title(
    "Health Facilities in D.G. Khan District",
    fontsize=16,
    pad=15
)

# Remove axes
ax.set_axis_off()

# Save high-resolution map
fig.savefig(
    "month-03/week-10/health_facilities_map.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

print("Map saved successfully!")