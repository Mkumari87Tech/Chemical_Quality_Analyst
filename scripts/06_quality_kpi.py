import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

total_batches = len(df)

passed = len(df[df["Status"] == "Pass"])

failed = len(df[df["Status"] == "Fail"])

pass_rate = (passed / total_batches) * 100

print("Total Batches:", total_batches)

print("Passed:", passed)

print("Failed:", failed)

print("Pass Rate:", round(pass_rate,2), "%")