import geopandas as gpd
from shapely.geometry import Polygon
from shapely.validation import explain_validity

paigan = Polygon([(0, 0), (2, 2), (2, 0), (0, 2), (0, 0)])
print("valid:", paigan.is_valid)
print("why:", explain_validity(paigan))

layer = gpd.GeoDataFrame({"name": ["paigan"]}, geometry=[paigan], crs="EPSG:32642")
layer["geometry"] = layer.geometry.make_valid()
print("Valid now:", layer.is_valid.all)
print("New type:", layer.geom_type.iloc[0])