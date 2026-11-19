import geopandas as gpd

# Read datasets
wards = gpd.read_file(
    "data/processed/wards.gpkg",
    layer="wards"
)

facilities = gpd.read_file(
    "data/processed/facilities.gpkg",
    layer="facilities"
)

# Display original CRS
print("Wards CRS:", wards.crs)
print("Facilities CRS:", facilities.crs)

# Estimate suitable UTM CRS from wards
print("Suggested UTM:", wards.estimate_utm_crs())

# Reproject facilities to match wards
facilities_utm = facilities.to_crs(wards.crs)

print("Matching CRS:", facilities_utm.crs)