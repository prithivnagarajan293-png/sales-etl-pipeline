import pandas as pd

# Read raw data
file_path = "../data/raw/sales_data.csv"
df = pd.read_csv(file_path)

print("Original Data:\n")
print(df.head())

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Remove rows with missing values
df.dropna(inplace=True)

# Create new column
df["total_amount"] = df["quantity"] * df["price"]

# Save cleaned data
output_path = "../data/cleaned/cleaned_sales_data.csv"
df.to_csv(output_path, index=False)

print("\nTransformation Completed Successfully!")
print("\nCleaned Data:\n")
print(df.head())
print("\nTotal Rows After Cleaning:", len(df))