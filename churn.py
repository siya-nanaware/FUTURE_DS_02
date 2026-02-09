import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()

df["ChurnFlag"] = df["Churn"].map({"Yes": 1, "No": 0})

churn_rate = df["ChurnFlag"].mean()

churn_by_contract = df.groupby("Contract")["ChurnFlag"].mean().sort_values(ascending=False)

churn_by_payment = df.groupby("PaymentMethod")["ChurnFlag"].mean().sort_values(ascending=False)

avg_tenure_churned = df[df["Churn"] == "Yes"]["tenure"].mean()
avg_tenure_retained = df[df["Churn"] == "No"]["tenure"].mean()

plt.figure(figsize=(8,5))
churn_by_contract.plot(kind="bar")
plt.ylabel("Churn Rate")
plt.tight_layout()
plt.savefig("churn_by_contract.png")
plt.close()

plt.figure(figsize=(8,5))
churn_by_payment.plot(kind="bar")
plt.ylabel("Churn Rate")
plt.tight_layout()
plt.savefig("churn_by_payment.png")
plt.close()

tenure_bins = pd.cut(df["tenure"], bins=[0,12,24,36,48,60,72])
cohort = df.groupby(tenure_bins)["ChurnFlag"].mean()

plt.figure(figsize=(8,5))
cohort.plot(kind="line", marker="o")
plt.ylabel("Churn Rate")
plt.xlabel("Tenure (Months)")
plt.tight_layout()
plt.savefig("churn_by_tenure.png")
plt.close()

summary = pd.DataFrame({
    "Overall Churn Rate": [churn_rate],
    "Avg Tenure (Churned)": [avg_tenure_churned],
    "Avg Tenure (Retained)": [avg_tenure_retained]
})

summary.to_csv("churn_summary.csv", index=False)

print("Customer Retention & Churn Analysis Completed Successfully")