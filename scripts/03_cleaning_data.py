import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

df.drop_duplicates(inplace=True)

df["Date"] = pd.to_datetime(df["Date"])

print("Data Cleaned Successfully")

print(df.head())