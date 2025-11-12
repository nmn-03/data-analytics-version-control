import pandas as pd

df = pd.read_csv("sample.csv")
df.dropna(inplace=True)
print("Data cleaning complete.")
