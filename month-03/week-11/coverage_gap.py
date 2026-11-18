import geopandas as gpd

wards = gpd.read_file("data/processed/wards.gpkg", layer="wards").to_crs(epsg=32642)
facilities = gpd.read_file("data/processed/facilities.gpkg", layer="facilities").to_crs(epsg=32642)

wards["area_km2"] = wards.area / 1000000


reach = facilities[["geometry"]].copy()
reach["geometry"] =reach.buffer(7000)
reach = reach.dissolve()

uncovered = gpd.overlay(wards, reach, how="difference")
uncovered["uncovered_km2"] = uncovered.area / 1000000
gaps = uncovered[["ward_name", "uncovered_km2"]]
result = wards.merge(gaps, on="ward_name", how="left")
share = result["uncovered_km2"] / result["area_km2"]
result["uncovered_pct"] = share.round
print((result[["ward_name", "area_km2", "uncovered_km2", "uncovered_pct"]].round(2)))

                     