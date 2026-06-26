import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

total = len(df)

passed = len(df[df["Status"]=="Pass"])

failed = len(df[df["Status"]=="Fail"])

pass_rate = round((passed/total)*100,2)

summary = f"""
QUALITY CONTROL PROJECT SUMMARY

Total Batches: {total}

Passed Batches: {passed}

Failed Batches: {failed}

Pass Rate: {pass_rate} %

Average Purity: {round(df['Purity'].mean(),2)}

Average Moisture: {round(df['Moisture'].mean(),2)}
"""

with open(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports\project_summary.txt",
    "w"
) as file:
    file.write(summary)

print("Summary Created")