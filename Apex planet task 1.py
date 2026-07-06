import pandas as pd
# Load dataset
df = pd.read_excel(r"C:\Users\dell\Downloads\Aplex planet task 1\ApexPlanet_DataAnalytics_Dataset.xlsx")

# View first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Summary statistics
print(df.describe())


# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Data types
print("\nData Types:")
print(df.dtypes)
# Fill missing values
df["City"] = df["City"].fillna("Unknown")

print("\nMissing Values After Filling:")
print(df.isnull().sum())
# Remove duplicate rows
df = df.drop_duplicates()

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())
# Convert Order_Date to Date format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print(df["Order_Date"].head())
# Create Age Group
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 25, 40, 60, 100],
    labels=["Young", "Adult", "Middle Age", "Senior"]
)

print(df[["Age", "Age_Group"]].head())
# Save cleaned dataset
df.to_excel("Cleaned_ApexPlanet_Data.xlsx", index=False)
print("Dataset cleaned and saved successfully!")
