import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

mean = df["Purity"].mean()

std = df["Purity"].std()

ucl = mean + (3 * std)

lcl = mean - (3 * std)

print("Mean:", round(mean,2))

print("UCL:", round(ucl,2))

print("LCL:", round(lcl,2))