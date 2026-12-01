import rasterio

with rasterio.open("Data/raw/dem.tif") as src:
    print("width x height:", src.width, "x", src.height)
    print("Bands:", src.count)
    print("Data type:", src.res)
    print("CRS:", src.crs)
    print("pixel:", src.res)
    print("Bounds:", src.bounds)
    print("Nodata:", src.nodata)
    print("Transform:")
    print(src.transform)


