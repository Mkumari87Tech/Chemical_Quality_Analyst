import pandas as pd
import os

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

os.makedirs(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports",
    exist_ok=True
)

summary = pd.DataFrame({
    "Metric": [
        "Total Batches",
        "Average Purity",
        "Average Moisture"
    ],
    "Value": [
        len(df),
        round(df["Purity"].mean(),2),
        round(df["Moisture"].mean(),2)
    ]
})

summary.to_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports\summary_report.xlsx",
    index=False
)

print("Report Generated Successfully")