from pathlib import Path
import geopandas as gpd

# Define project data paths
data_dir = Path("data/processed")
output_dir = Path("month-03/week-10")

# Create output folder if it does not exist
output_dir.mkdir(parents=True, exist_ok=True)

# Read GIS layers
wards = gpd.read_file(data_dir / "wards.gpkg", layer="wards")
facilities = gpd.read_file(data_dir / "facilities.gpkg", layer="facilities")

# Save ward attributes as CSV (without geometry)
wards.drop(columns="geometry").to_csv(
    data_dir / "wards_table.csv",
    index=False
)

# Save a copy of wards and facilities in a new GeoPackage
output_gpkg = output_dir / "week-10_save_output.gpkg"

wards.to_file(
    output_gpkg,
    layer="wards_copy",
    driver="GPKG"
)

facilities.to_file(
    output_gpkg,
    layer="facilities_copy",
    driver="GPKG",
    mode="a"
)

# Display saved layers
print("Saved GeoPackage layers:")
print(gpd.list_layers(output_gpkg))

print("Ward records:", len(wards))
print("Health facilities:", len(facilities))
print("Output saved successfully!")

