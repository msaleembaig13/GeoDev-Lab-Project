import pandas as pd
import geopandas as gpd

wards = gpd.read_file(
    "data/processed/wards.gpkg",
    layer="wards"
)

pop = pd.read_csv("data/raw/ward_population.csv")

print("Ward columns:", wards.columns.tolist())
print("Population columns:", pop.columns.tolist())


def clean_name(name):
    return str(name).strip().upper().replace("_", " ")


wards["join_key"] = wards["ward_name"].apply(clean_name)
pop["join_key"] = pop["ward"].apply(clean_name)

joined = wards.merge(pop,on="join_key",how="left")

matched = joined["tehsil_population"].notnull().sum()
print("Matched after cleaning:", matched, "of", len(wards))
print(joined[["ward_name", "tehsil_population"]])
