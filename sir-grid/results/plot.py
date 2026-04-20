import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("times.csv")

plt.plot(df["cores"], df["speedup"], marker='o')
plt.xlabel("Cores")
plt.ylabel("Speed-up")
plt.title("Strong Scaling SIR")
plt.grid()

plt.savefig("speedup.png")
plt.show()
