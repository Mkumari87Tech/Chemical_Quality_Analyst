import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

print(df.describe())