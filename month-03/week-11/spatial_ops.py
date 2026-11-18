import geopandas as gpd

wards = gpd.read_file("data/processed/wards.gpkg", layer="wards").to_crs(epsg=32642)
facilities = gpd.read_file("data/processed/facilities.gpkg", layer="facilities").to_crs(epsg=32642)

# buffer operation
reach = facilities.copy()
reach["geometry"] = facilities.buffer(7000)
print("buffered", len(reach), "facilities")

# count the facilities per ward
joined = gpd.sjoin(facilities, wards[["wards_name", "geometry"]],  how="inner", predicate="within")
counts = (joined.groupby("ward_name").size().rename("facility_count").reset_index())
print("Wards:", wards.columns.tolist())
print("Counts:", counts.columns.tolist())
wards = wards.merge(counts, on="ward_name", how="left")
wards["facility_count"] = wards["facility_count"].fillna(0).astype(int)
print(wards[["ward_name", "facility_count"]])
print("total counted:",wards["facility_count"].sum(), "of", len(facilities))
