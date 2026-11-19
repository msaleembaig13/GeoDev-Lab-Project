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

# Reproject facilities to wards CRS
facilities = facilities.to_crs(wards.crs)

# Spatial join
ward_fields = wards[["ward_name", "geometry"]].rename(
    columns={"ward_name": "matched_ward"}
)

joined = gpd.sjoin(
    facilities,
    ward_fields,
    how="inner",
    predicate="within"
)

# Count facilities in each ward
counts = (
    joined.groupby("matched_ward")
    .size()
    .reset_index(name="facility_count")
)

# Rename field so it matches the original wards layer
counts = counts.rename(columns={"matched_ward": "ward_name"})

# Add counts to all wards, including wards with zero facilities
result = wards.merge(counts, on="ward_name", how="left")
result["facility_count"] = result["facility_count"].fillna(0).astype(int)

print("\nFacility count by ward:")
print(result[["ward_name", "facility_count"]])

print("\nTotal facilities:", len(facilities))
print("Total counted:", result["facility_count"].sum())

# Save output
result.to_file(
    "data/processed/wards_facility_counts.gpkg",
    layer="wards_facility_counts",
    driver="GPKG"
)

print("\nOutput saved successfully!")