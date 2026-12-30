# ==========================================
# PRETERM BIRTH STUDY
# 01 - Import and inspect data
# ==========================================

# 1. Import libraries
import pandas as pd
import numpy as np

# 2. Import dataset
file_path = "Syntetisk_datasæt_10000.csv"

df = pd.read_csv(file_path)

# 3. Display basic information
print("\n--- DATASET OVERVIEW ---")

print("Number of observations:", len(df))
print("Number of variables:", len(df.columns))

# 4. Display variable names
print("\n--- VARIABLES ---")
print(df.columns.tolist())

# 5. Display first five observations
print("\n--- FIRST FIVE OBSERVATIONS ---")
print(df.head())

# 6. Display data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 7. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 8. Summary statistics
print("\n--- SUMMARY STATISTICS ---")
print(df.describe(include="all"))

# 9. Check duplicate observations
print("\n--- DUPLICATES ---")
print("Number of duplicate rows:", df.duplicated().sum())
