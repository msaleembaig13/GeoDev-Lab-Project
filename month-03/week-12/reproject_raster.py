import os
import rasterio
from pathlib import Path
from rasterio.warp import calculate_default_transform, reproject, Resampling

# --------------------------------------------------
# 1. Configure PROJ environment
# --------------------------------------------------

rasterio_path = Path(rasterio.__file__).parent
proj_db = next(rasterio_path.rglob("proj.db"), None)

if proj_db is None:
    raise FileNotFoundError(
        "PROJ database (proj.db) not found in Rasterio installation."
    )

os.environ["PROJ_DATA"] = str(proj_db.parent)
os.environ["PROJ_LIB"] = str(proj_db.parent)

# --------------------------------------------------
# 2. Define target CRS
# --------------------------------------------------

target_crs = "EPSG:4326"

# --------------------------------------------------
# 3. Open source DEM
# --------------------------------------------------

with rasterio.open("data/raw/dem.tif") as src:

    # Calculate destination transform and dimensions
    transform, width, height = calculate_default_transform(
        src.crs,
        target_crs,
        src.width,
        src.height,
        *src.bounds
    )

    # --------------------------------------------------
    # 4. Update raster metadata
    # --------------------------------------------------

    profile = src.profile.copy()

    profile.update(
        crs=target_crs,
        transform=transform,
        width=width,
        height=height
    )

    # --------------------------------------------------
    # 5. Reproject DEM
    # --------------------------------------------------

    with rasterio.open(
        "data/processed/dem_wgs84.tif",
        "w",
        **profile
    ) as dst:

        reproject(
            source=rasterio.band(src, 1),
            destination=rasterio.band(dst, 1),
            src_transform=src.transform,
            src_crs=src.crs,
            dst_transform=transform,
            dst_crs=target_crs,
            resampling=Resampling.bilinear,
        )


with rasterio.open("data/processed/dem_wgs84.tif") as check:

    print("New CRS:", check.crs)
    print("New pixel size:", check.res)
    print("New dimensions:", check.width, check.height)
    print("PROJ database:", proj_db)