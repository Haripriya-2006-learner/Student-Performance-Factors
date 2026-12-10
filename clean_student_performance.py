import pandas as pd
import numpy as np

# Paths
ORIGINAL_PATH = r"C:\Users\Haripriya\OneDrive\Desktop\StudentPerformanceFactors.csv"
OUTPUT_PATH = r"C:\Users\Haripriya\OneDrive\Desktop\student\StudentPerformanceFactors_processed.csv"

# 1. Read the original CSV file using Pandas (original file is never modified)
df = pd.read_csv(ORIGINAL_PATH)

# 2. Display original dataset shape and column names
print("Original dataset shape:", df.shape)
print("Column names:", df.columns.tolist())

# 3. Check missing values in every column
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 4. Handle missing values appropriately on a separate copy
df_clean = df.copy()

num_cols = df_clean.select_dtypes(include=[np.number]).columns.tolist()
cat_cols = df_clean.select_dtypes(include=["object", "category", "string"]).columns.tolist()

for col in num_cols:
    if df_clean[col].isnull().sum() > 0:
        fill_val = df_clean[col].median() if abs(df_clean[col].skew()) > 1.0 else df_clean[col].mean()
        df_clean[col] = df_clean[col].fillna(fill_val)

for col in cat_cols:
    if df_clean[col].isnull().sum() > 0:
        mode_val = df_clean[col].mode()[0]
        df_clean[col] = df_clean[col].fillna(mode_val)
        print(f"Filled '{col}' missing values using mode: '{mode_val}'")

# 5. Check duplicate rows and remove them if necessary
dup_count = df_clean.duplicated().sum()
print("\nDuplicate rows before cleaning:", dup_count)
if dup_count > 0:
    df_clean = df_clean.drop_duplicates().reset_index(drop=True)

# 6. Check incorrect data types
print("\nData types:")
print(df_clean.dtypes)

# 7 & 8. Standardization / Categorical transformation:
# Not applied here because this dataset is prepared for EDA, statistical analysis,
# and visualization (not machine learning), so original scales and labels are preserved.

# 10. Save the cleaned dataset inside the project folder
df_clean.to_csv(OUTPUT_PATH, index=False)
print("\nSaved cleaned dataset to:", OUTPUT_PATH)

# 11. Display final validation results
df_verified = pd.read_csv(OUTPUT_PATH)
print("\n--- Final Summary ---")
print("Original dataset shape :", df.shape)
print("Cleaned dataset shape  :", df_verified.shape)
print("Missing values after cleaning:")
print(df_verified.isnull().sum())
print("Duplicate count after cleaning:", df_verified.duplicated().sum())
print("Final column names:", df_verified.columns.tolist())
print("Final data types:")
print(df_verified.dtypes)
