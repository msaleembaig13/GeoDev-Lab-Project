import geopandas as gpd

wards = gpd.read_file("data/processed/wards.gpkg", layer="wards")
first = wards.geometry.iloc[0].geoms[0].exterior.coords[0]
print("orignal first corner:", first)

projected = wards.to_crs(epsg=32642)
print("after to_crs:", projected.geometry.iloc[0].geoms[0].exterior.coords[0])

wrongly_labelled = wards.set_crs(epsg=32642, allow_override=True)
print("after set.crs:", wrongly_labelled.geometry.iloc[0].geoms[0].exterior.coords[0])
print("label now says:", wrongly_labelled.crs)

wrongly_labelled.to_file(
    "data/processed/wards_wrongly_labelled.gpkg",
    layer="wards",
    driver="GPKG"
)