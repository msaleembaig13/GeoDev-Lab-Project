import geopandas as gpd
import pandas as pd

# Read datasets
wards = gpd.read_file(
    "data/processed/wards.gpkg",
    layer="wards"
)

facilities = gpd.read_file(
    "data/processed/facilities.gpkg",
    layer="facilities"
)

# Use a projected CRS measured in metres
wards = wards.to_crs(epsg=32642)
facilities = facilities.to_crs(epsg=32642)

# Create 2 km buffers
buffers = facilities[["geometry"]].copy()
buffers["geometry"] = facilities.geometry.buffer(2000)

# Dissolve all overlapping buffers
coverage = buffers.dissolve()

# Find uncovered areas inside wards
wards_union = wards.dissolve()
uncovered_geometry = wards_union.geometry.iloc[0].difference(
    coverage.geometry.iloc[0]
)

# Create output GeoDataFrame
uncovered = gpd.GeoDataFrame(
    {"coverage_status": ["Uncovered"]},
    geometry=[uncovered_geometry],
    crs=wards.crs
)

# Save outputs
coverage.to_file(
    "data/processed/facility_coverage.gpkg",
    layer="facility_coverage",
    driver="GPKG"
)

uncovered.to_file(
    "data/processed/uncovered_areas.gpkg",
    layer="uncovered_areas",
    driver="GPKG"
)

print("Coverage area km2:",
      round(coverage.geometry.area.sum() / 1_000_000, 2))

print("Uncovered area km2:",
      round(uncovered.geometry.area.sum() / 1_000_000, 2))