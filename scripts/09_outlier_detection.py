import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

Q1 = df["Purity"].quantile(0.25)

Q3 = df["Purity"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - (1.5 * IQR)

upper = Q3 + (1.5 * IQR)

outliers = df[
    (df["Purity"] < lower) |
    (df["Purity"] > upper)
]

print(outliers)