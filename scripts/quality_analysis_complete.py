# to load data
import pandas as pd

file_path = r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"

df = pd.read_excel(file_path)

print(df.head())

#to inspect data
import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

print("\nDataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

#to clean data
import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

df.drop_duplicates(inplace=True)

df["Date"] = pd.to_datetime(df["Date"])

print("Data Cleaned Successfully")

print(df.head())

#for performing basic analysis
import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

print(df.describe())

#for performing pass_fail analysis
import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

result = df["Status"].value_counts()

print(result)

#for creating quality KPIs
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

#for product analysis
import pandas as pd

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

avg_purity = df.groupby(
    "Product"
)["Purity"].mean()

print(avg_purity)

#for SPC analysis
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

#for detecting outliers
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

#to generate reports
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

#creating pass_fail chart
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

#Creating product wise purity chart
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\data\quality_data.xlsx"
)

avg = df.groupby("Product")["Purity"].mean()

plt.figure(figsize=(8,5))

avg.plot(kind="bar")

plt.title("Average Purity By Product")

plt.ylabel("Purity")

plt.tight_layout()

plt.savefig(
    r"C:\Users\User\Desktop\Chemical_Quality_Analyst\reports\product_purity.png"
)

plt.show()

#developing SPC control chart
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

#Making project summary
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