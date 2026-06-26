import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

plt.figure(figsize=(10,5))

plt.plot(
    df["Batch_ID"],
    df["Purity"],
    marker="o"
)

plt.title("Purity Trend")

plt.xlabel("Batch")

plt.ylabel("Purity")

plt.xticks(rotation=90)

plt.show()