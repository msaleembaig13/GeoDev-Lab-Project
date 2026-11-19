import geopandas as gpd

# Read wards
wards = gpd.read_file(
    "data/processed/wards.gpkg",
    layer="wards"
)

# Check geometry validity
print("Before repair:")
print(wards.geometry.is_valid.value_counts())

# Explain invalid geometries
invalid = wards[~wards.geometry.is_valid]

for index, geometry in invalid.geometry.items():
    print(index, ":", geometry.is_valid)

# Repair geometries
wards["geometry"] = wards.geometry.make_valid()

# Check after repair
print("\nAfter repair:")
print(wards.geometry.is_valid.value_counts())

# Inspect geometry types
print("\nGeometry types:")
print(wards.geometry.geom_type.value_counts())

# Save repaired dataset
wards.to_file(
    "data/processed/wards_validated.gpkg",
    layer="wards_validated",
    driver="GPKG"
)

print("\nValidated file saved!")
