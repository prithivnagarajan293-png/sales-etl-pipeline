import pandas as pd

# File path
file_path = "../data/raw/sales_data.csv"

# Read CSV file
df = pd.read_csv(file_path)

# Display first 5 rows
print("Sales Data Extracted Successfully:\n")
print(df.head())

# Display total rows
print("\nTotal Rows:", len(df))