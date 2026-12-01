import numpy as np
import rasterio

folder = "Data/raw/landsat/"
scene  = "LC08_L2SP_151039_20251125_20251203_02_T1"
with rasterio.open(folder + scene +"_SR_B4.TIF")as src:
    red_raw = src.read(1).astype("float32")
    profile = src.profile
with rasterio.open(folder + scene +"_SR_B5.TIF") as src:
    nir_raw = src.read(1).astype("float32")
valid = (red_raw > 0) & (nir_raw > 0)
red = red_raw * 0.0000275 - 0.2
nir = nir_raw * 0.0000275 - 0.2
ndvi = np.full(red.shape, 0, dtype="float32")
total = nir + red
ok = valid & (total != 0)
ndvi[ok] = (nir[ok] - red[ok]) / total[ok]
low = round(float(ndvi[ok].min()), 3)
high = round(float(ndvi[ok].max()), 3)
print("NDVI range:", low, "to", high)
print("Mean NDVI:", round(float(ndvi[ok].mean()), 3))
profile.update(dtype="float32", nodata=0, count=1)
with rasterio.open("data/processed/ndvi.tif", "w", **profile) as dst:
 dst.write(ndvi, 1)
print("Saved data/processed/ndvi.tif")
