import pandas as pd

pop = pd.read_csv("data/raw/ward_population.csv")

big = pop[pop["tehsil_population"] > 35000]
print(big)
print("wards over 35,000:", len(big))

ranked = pop.sort_values("tehsil_population", ascending=False)
print(ranked.head(12))

pop["population_thousands"] = pop["tehsil_population"].sum() / 1000
print(pop.head(3))
print("Total Population:", pop["population_thousands"].sum())

