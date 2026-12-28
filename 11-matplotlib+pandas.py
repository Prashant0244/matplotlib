import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("11-data.csv")

type_count = df["Type1"].value_counts(ascending=True)

plt.barh(type_count.index, type_count.values, color="#369ec7", edgecolor="black")

plt.title("# of Pokemon by Primary Type")
plt.xlabel("Count")
plt.ylabel("Pokemons")

plt.tight_layout()
plt.show()
