from pyproj import Transformer

to_utm = Transformer.from_crs("EPSG:4326","EPSG:32642",always_xy=True)
x,y = to_utm.transform(70.64, 30.05)

print("UTM Easting:", round(x,1), "Northing:", round(x,1))

