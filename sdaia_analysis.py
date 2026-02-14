# Step 1: Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Load the Dataset
file_path = "SDAIA Budget 2023.csv"
df_raw = pd.read_csv(file_path)

print("Dataset Shape (rows, columns):")
print(df_raw.shape)

print("\nFirst 5 Rows:")
print(df_raw.head())

print("\nColumn Names:")
print(df_raw.columns)

print("\nDataset Information:")
print(df_raw.info())

# Step 3: Clean the Dataset
df = pd.read_csv(file_path, skiprows=3, header=None, engine="python")
df.columns = ["Budget Item", "Original Budget", "Revised Budget", "Actual Spending", "Spending Percentage"]

df = df.dropna(subset=["Budget Item"])

df["Original Budget"] = (
    df["Original Budget"].astype(str).str.replace(",", "", regex=False).str.strip()
)
df["Revised Budget"] = (
    df["Revised Budget"].astype(str).str.replace(",", "", regex=False).str.strip()
)
df["Actual Spending"] = (
    df["Actual Spending"].astype(str).str.replace(",", "", regex=False).str.strip()
)
df["Spending Percentage"] = (
    df["Spending Percentage"].astype(str).str.replace("%", "", regex=False).str.strip()
)

df["Original Budget"] = pd.to_numeric(df["Original Budget"], errors="coerce")
df["Revised Budget"] = pd.to_numeric(df["Revised Budget"], errors="coerce")
df["Actual Spending"] = pd.to_numeric(df["Actual Spending"], errors="coerce")
df["Spending Percentage"] = pd.to_numeric(df["Spending Percentage"], errors="coerce")

df = df.dropna(subset=["Revised Budget", "Actual Spending", "Spending Percentage"])

print("\nCleaned Dataset Preview:")
print(df.head())

# Step 4: Create a New Column: Group
def spending_group(row):
    if row["Spending Percentage"] >= 95:
        return "High"
    elif row["Spending Percentage"] >= 80:
        return "Medium"
    else:
        return "Low"

df["Group"] = df.apply(spending_group, axis=1)

# Step 5: Spending Rate by Group
spending_rates = (df.groupby("Group")["Spending Percentage"].mean() / 100)

print("\nSpending Rate by Group (Probability):")
print(spending_rates)

# Plot 1: Spending Rate by Group
spending_rates.plot(kind="bar")
plt.title("Spending Rate: High vs Medium vs Low")
plt.ylabel("Spending Probability")
plt.xlabel("Group")
plt.tight_layout()
plt.show()

# Plot 2: Count of Budget Items by Group
df["Group"].value_counts().plot(kind="bar")
plt.title("Budget Item Count by Group - SDAIA 2023")
plt.xlabel("Group")
plt.ylabel("Number of Budget Items")
plt.tight_layout()
plt.show()
