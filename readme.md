📊 Customer Churn & Retention Analysis
---------------------------------------------------------------------------------------------
📌 Project Overview
---

This project performs an exploratory data analysis (EDA) on a telecom customer dataset to understand customer churn behavior and identify key factors influencing retention.
The analysis focuses on contract type, payment method, and customer tenure, and outputs actionable insights through visualizations and summary metrics.

------------------------------------------------------------------------------------------------------------
🗂 Dataset
---
Source: Telco Customer Churn Dataset

File: WA_Fn-UseC_-Telco-Customer-Churn.csv

Target Variable: Churn (Yes / No)

----
⚙️ Key Steps Performed
---

1️⃣ Data Preprocessing

---
Converted TotalCharges to numeric values

Removed rows with missing or invalid data

Encoded churn as a binary flag:

Yes → 1

No → 0

---
2️⃣ Churn Metrics Analysis
---
Calculated overall churn rate

Computed average tenure for:

Churned customers

Retained customers

---
3️⃣ Behavioral Analysis
---

Churn by Contract Type

Churn by Payment Method

Churn by Customer Tenure Cohorts

---
📈 Visualizations Generated
---

The project automatically saves the following plots:

churn_by_contract.png → Churn rate by contract type

churn_by_payment.png → Churn rate by payment method

churn_by_tenure.png → Churn rate across tenure cohorts

---
📄 Output Files
---
churn_summary.csv

Overall churn rate

Average tenure (churned vs retained)

---
🧠 Key Insights
---
Customers on short-term contracts exhibit higher churn

Certain payment methods are more strongly associated with churn

Lower tenure customers are significantly more likely to churn

These insights can help businesses design better retention strategies and reduce customer attrition.

---
🛠 Tech Stack
---
Python

Pandas

Matplotlib

CSV Data Processing

---
▶️ How to Run
---
pip install pandas matplotlib

python churn_analysis.py

---
🎯 Use Cases
---
Customer retention strategy planning

Churn risk analysis

Business intelligence & reporting


Internship / academic ML & data analysis projects
