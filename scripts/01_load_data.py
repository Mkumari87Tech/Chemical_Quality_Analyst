import pandas as pd

file_path = r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"

df = pd.read_excel(file_path)

print(df.head())