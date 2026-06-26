import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

avg = df.groupby("Product")["Purity"].mean()

plt.figure(figsize=(8,5))

avg.plot(kind="bar")

plt.title("Average Purity By Product")

plt.ylabel("Purity")

plt.tight_layout()

plt.savefig(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports\product_purity.png"
)

plt.show()