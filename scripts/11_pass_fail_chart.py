import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

counts = df["Status"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%"
)

plt.title("Pass vs Fail Distribution")

plt.savefig(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports\pass_fail_pie.png"
)

plt.show()