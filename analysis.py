"""COVID data cleaning and analysis practice (sample data only).

Run:
    python analysis.py
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Sample practice data with missing values and one duplicate row
data = {
    "date": ["2021-01-01", "2021-01-02", "2021-01-03", "2021-01-03",
             "2021-01-04", "2021-01-05"],
    "state": ["Andhra Pradesh", "Telangana", "Andhra Pradesh",
              "Andhra Pradesh", "Telangana", "Karnataka"],
    "cases": [100, 80, 120, 120, np.nan, 90],
    "recovered": [90, 70, 110, 110, 60, np.nan],
}
df = pd.DataFrame(data)

print("Raw data:")
print(df)
print("\nMissing values:")
print(df.isnull().sum())

# --- Data cleaning ---
df = df.drop_duplicates()
df["cases"] = df["cases"].fillna(0)
df["recovered"] = df["recovered"].fillna(0)
df["date"] = pd.to_datetime(df["date"])

print("\nCleaned data:")
print(df)

# --- Analysis ---
print("\nTotal cases by state:")
summary = df.groupby("state")[["cases", "recovered"]].sum()
print(summary)

summary["cases"].plot(kind="bar", color="teal")
plt.title("Total Cases by State (Sample Data)")
plt.xlabel("State")
plt.ylabel("Cases")
plt.tight_layout()
plt.savefig("cases_by_state.png")
plt.show()
