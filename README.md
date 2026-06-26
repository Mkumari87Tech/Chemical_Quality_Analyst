# Chemical Quality Analytics Project

## Project Overview

This project analyzes chemical manufacturing quality data using Python and Power BI.

The objective is to monitor product quality, evaluate batch performance, identify process variations, and generate business insights for quality control.

---

## Tools Used

- Python
- Pandas
- Matplotlib
- Microsoft Excel
- Power BI
- GitHub

---

## Dataset Information

The dataset contains chemical batch production records with the following fields:

| Column Name | Description |
|------------|-------------|
| Batch_ID | Unique batch number |
| Date | Production date |
| Product | Product type |
| Purity | Product purity (%) |
| Moisture | Moisture content (%) |
| pH | pH value |
| Status | Pass / Fail |

---

## Project Structure

```text
Chemical_Quality_Analyst
│
├── data
│   └── quality_data.xlsx
│
├── scripts
│   ├── 01_load_data.py
│   ├── 02_data_inspection.py
│   ├── 03_data_cleaning.py
│   ├── 04_basic_statistics.py
│   ├── 05_pass_fail_analysis.py
│   ├── 06_quality_kpi.py
│   ├── 07_product_analysis.py
│   ├── 08_spc_analysis.py
│   ├── 09_outlier_detection.py
│   ├── 10_report_generation.py
│   ├── 11_purity_graph.py
│   ├── 12_spc_chart.py
│   └── quality_analysis_complete.py
│
├── reports
│
└── dashboard
```

---

## Analysis Performed

### Data Inspection
- Dataset validation
- Data type verification
- Missing value analysis

### Data Cleaning
- Duplicate removal
- Date formatting

### KPI Analysis
- Total batches
- Pass rate
- Average purity
- Average moisture

### Product Analysis
- Product-wise purity comparison
- Quality trend analysis

### SPC Analysis
- Mean calculation
- Upper Control Limit (UCL)
- Lower Control Limit (LCL)

### Outlier Detection
- IQR-based outlier identification

### Report Generation
- Automated Excel summary report

### Data Visualization
- Purity trend chart
- Pass vs Fail chart
- Product purity chart
- SPC control chart

---

## Key Findings

- Total Batches: 30
- Passed Batches: 22
- Failed Batches: 8
- Pass Rate: 73.33%
- Average Purity: 97.67%
- No significant outliers detected
- Chem-A achieved the highest average purity

---

## Power BI Dashboard

The Power BI dashboard includes:

- KPI Cards
- Pass vs Fail Analysis
- Product-wise Purity Analysis
- Purity Trend Monitoring
- Interactive Filters

---

## Skills Demonstrated

- Data Analysis
- Business Analytics
- Quality Control Analytics
- Statistical Process Control (SPC)
- Data Visualization
- Power BI Dashboard Development
- Excel Reporting
- GitHub Project Management

---

## Author

M_Kumari

M.Sc. Chemistry | MCA (Pursuing)

Aspiring Data Analyst | Business Analyst | Quality Analyst

Data Analytics and Quality Control Enthusiast with a background in Chemistry and ongoing MCA studies. Passionate about transforming data into actionable business insights using Python, Excel, and Power BI.