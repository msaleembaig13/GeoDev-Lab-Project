import geopandas as gpd

wards = gpd.read_file("data/processed/wards.gpkg", layer="wards").to_crs(epsg=32642)
roads = gpd.read_file("data/processed/roads.gpkg", layer="roads").to_crs(epsg=32642)

paigan = wards[wards["ward_name"] =="paigan"]

paigan_roads = gpd.clip(roads, paigan)
print("Roads in paigan:", len(paigan_roads))
print("Roads lenth in paigan:", round(paigan_roads.length.sum() / 1000, 2), "km")

# Merging wards into Gadai

# Select Gadai ward
gadai_wards = wards[
    wards["ward_name"].str.strip().str.lower() == "gadai"
]

# Dissolve selected polygons
Gadai = gadai_wards.dissolve()

# Calculate area in square kilometres
Gadai["area_km2"] = (
    Gadai.geometry.area / 1_000_000
).round(1)

print("GADAI area:", Gadai["area_km2"].iloc[0], "km2")