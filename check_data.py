import pandas as pd

# Load dataset
data = pd.read_csv("data/ocean_data.csv")

# First 5 rows print
print(data.head())

# Shape check
print("\nDataset Shape:", data.shape)

# Null values check
print("\nMissing Values:\n", data.isnull().sum())
print(data.head())
print("\nDataset Shape:", data.shape)
print("\nMissing Values:\n", data.isnull().sum())