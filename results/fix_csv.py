import pandas as pd

df = pd.read_csv("times.csv")
t1 = df["time"][0]
df["speedup"] = t1 / df["time"]
df.to_csv("times.csv", index=False)
print(df)
