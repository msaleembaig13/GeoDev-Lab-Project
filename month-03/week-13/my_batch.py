# Docstring
"""Convert every facility CSV in a folder into a GeoPackage of points

Run from the root of your repository:
uv run month-03/week-13/my_batch.py
"""

import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

# Settings
INPUT_FOLDER = Path("data/raw/dgkhan_facilities")
OUTPUT_FOLDER = Path("data/processed/dgkhan_points")
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch.log")
WORKING_CRS = "EPSG:32642"
OVERWRITE = False

# Create required directories BEFORE configuring logging
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
SUMMARY_FILE.parent.mkdir(parents=True, exist_ok=True)

# Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ],
    force=True,
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)

# Function 1: Read and validate facility CSV
def read_facilities(csv_path):

    table = pd.read_csv(csv_path)

    # Normalize column names
    table.columns = (
        table.columns
        .str.strip()
        .str.lower()
    )

    # Check required coordinate columns
    required = {"latitude", "longitude"}
    missing = required - set(table.columns)

    if missing:
        raise ValueError(
            f"{csv_path.name} is missing columns: {sorted(missing)}"
        )

    # Convert coordinates to numeric
    table["latitude"] = pd.to_numeric(
        table["latitude"], errors="coerce"
    )

    table["longitude"] = pd.to_numeric(
        table["longitude"], errors="coerce"
    )

    # Remove invalid coordinates
    table = table.dropna(
        subset=["latitude", "longitude"]
    )

    table = table[
        table["latitude"].between(-90, 90)
        & table["longitude"].between(-180, 180)
    ]

    if table.empty:
        raise ValueError("No valid facility coordinates found.")

    # Create point geometry
    point_data = gpd.GeoDataFrame(
        table,
        geometry=gpd.points_from_xy(
            table["longitude"],
            table["latitude"],
        ),
        crs="EPSG:4326",
    )

    # Reproject to UTM Zone 42N
    return point_data.to_crs(WORKING_CRS)


# Function 2: Process one CSV file
def process_one(csv_path):

    out_path = OUTPUT_FOLDER / f"{csv_path.stem}.gpkg"
    # Skip existing output
    if out_path.exists() and not OVERWRITE:
        logging.info( "Skipping %s: output already exists",csv_path.name,)
        return { "file": csv_path.name,"status": "skipped", "points": None,}

    # Read and validate CSV
    points = read_facilities(csv_path)

    # Export to GeoPackage
    points.to_file(
        out_path,
        layer=csv_path.stem,
        driver="GPKG",
    )

    count = len(points)

    logging.info(
        "Processed %s: %d facilities saved",
        csv_path.name,
        count,
    )

    return {
        "file": csv_path.name,
        "status": "Done",
        "points": count,
    }


# Function 3: Main batch processing
def main():

    start = time.perf_counter()

    results = []

    if not INPUT_FOLDER.exists():
        raise FileNotFoundError(
            f"Input folder not found: {INPUT_FOLDER.resolve()}"
        )

    csv_files = sorted(INPUT_FOLDER.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {INPUT_FOLDER.resolve()}"
        )

    logging.info("Found %d CSV files", len(csv_files))

    for csv_path in csv_files:

        try:
            result = process_one(csv_path)
            results.append(result)
        except Exception as error:
            logging.exception(
                "Failed processing %s",
                csv_path.name,
            )
            results.append({
                "file": csv_path.name,
                "status": "failed",
                "points": None,
            })

    # Create summary
    summary = pd.DataFrame(
        results,
        columns=["file", "status", "points"],
    )

    summary["points"] = summary["points"].astype("Int64")

    summary.to_csv(SUMMARY_FILE, index=False)

    elapsed = time.perf_counter() - start

    logging.info(
        "Finished %d files in %.2f seconds",
        len(results),
        elapsed,
    )
    print("\nProcessing Summary:")
    print(summary.to_string(index=False))

    print(f"\nOutput folder: {OUTPUT_FOLDER.resolve()}")
    print(f"Summary saved: {SUMMARY_FILE.resolve()}")
    print(f"Log saved: {LOG_FILE.resolve()}")

# the Entry point
if __name__ == "__main__":
    main()
