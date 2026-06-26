import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

mean = df["Purity"].mean()

std = df["Purity"].std()

ucl = mean + (3 * std)

lcl = mean - (3 * std)

plt.figure(figsize=(12,6))

plt.plot(
    df.index,
    df["Purity"],
    marker="o",
    label="Purity"
)

plt.axhline(
    mean,
    linestyle="--",
    label=f"Mean={mean:.2f}"
)

plt.axhline(
    ucl,
    linestyle="--",
    label=f"UCL={ucl:.2f}"
)

plt.axhline(
    lcl,
    linestyle="--",
    label=f"LCL={lcl:.2f}"
)

plt.title("SPC Control Chart")

plt.xlabel("Batch Number")
plt.ylabel("Purity")

plt.legend()

plt.tight_layout()

plt.savefig(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports\spc_chart.png"
)

plt.show()