from pathlib import Path
import pandas as pd

folder = Path("data/raw/dgkhan_facilities")

for file in sorted(folder.glob("*.csv")):
    df = pd.read_csv(file, nrows=5)

    print("\n" + "=" * 50)
    print("FILE:", file.name)
    print("COLUMNS:")
    
    for column in df.columns:
        print(f" - {repr(column)}")