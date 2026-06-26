import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

os.makedirs(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports",
    exist_ok=True
)

plt.figure(figsize=(10,5))

plt.plot(df["Batch_ID"], df["Purity"], marker="o")

plt.title("Purity Trend")
plt.xlabel("Batch ID")
plt.ylabel("Purity")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports\purity_trend.png"
)

plt.show()