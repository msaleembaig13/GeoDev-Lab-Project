from pathlib import Path

folder = Path("data/raw/dgkhan_facilities")
print("Folder exists:", folder.exists())
for path in sorted(folder.glob("*.csv")):
    print(path.name, "| stem:", path.stem, "| suffix:", path.suffix)
output = Path("data/processed") / "dgkhan_points"
output.mkdir(parents=True, exist_ok=True)
print("Output folder ready:", output)
