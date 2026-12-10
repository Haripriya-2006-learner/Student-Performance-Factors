import pandas as pd
import numpy as np

# ==============================================================================
# STEP 1: DATA UNDERSTANDING
# ==============================================================================
df = pd.read_csv("StudentPerformanceFactors.csv")

print("--- 1. First 5 Rows ---")
print(df.head())

print("\n--- 2. Last 5 Rows ---")
print(df.tail())

print("\n--- 3. Dataset Dimensions ---")
print("Shape (rows, columns):", df.shape)

print("\n--- 4. Column Names ---")
print(df.columns.tolist())

print("\n--- 5. Dataset Info ---")
df.info()

print("\n--- 6. Statistical Summary ---")
print(df.describe())

# ==============================================================================
# STEP 2: DATA CLEANING (using a separate copy df_clean)
# ==============================================================================
df_clean = df.copy()

# --- 2A. Missing Values ---
missing_counts = df_clean.isnull().sum()
missing_percent = (missing_counts / len(df_clean)) * 100
missing_summary = pd.DataFrame({
    "Missing_Count": missing_counts,
    "Missing_Percent": missing_percent.round(2),
})
print("\n--- 2A. Missing Values Summary ---")
print(missing_summary[missing_summary["Missing_Count"] > 0])

num_cols = df_clean.select_dtypes(include=[np.number]).columns.tolist()
cat_cols = df_clean.select_dtypes(include=["object", "category", "string"]).columns.tolist()

for col in num_cols:
    if df_clean[col].isnull().sum() > 0:
        if abs(df_clean[col].skew()) > 1.0:
            fill_val = df_clean[col].median()
            method = "median"
        else:
            fill_val = df_clean[col].mean()
            method = "mean"
        df_clean[col] = df_clean[col].fillna(fill_val)
        print(f"Filled '{col}' missing values with {method}: {fill_val:.2f}")

for col in cat_cols:
    if df_clean[col].isnull().sum() > 0:
        mode_val = df_clean[col].mode()[0]
        df_clean[col] = df_clean[col].fillna(mode_val)
        print(f"Filled '{col}' missing values with mode: '{mode_val}'")

# --- 2B. Duplicate Values ---
dup_count = df_clean.duplicated().sum()
print(f"\n--- 2B. Duplicate Rows Found: {dup_count} ---")
if dup_count > 0:
    print(df_clean[df_clean.duplicated(keep=False)])
    df_clean = df_clean.drop_duplicates().reset_index(drop=True)
    print(f"Dropped {dup_count} duplicate row(s). New shape: {df_clean.shape}")

# --- 2C. Inconsistent Values ---
for col in cat_cols:
    df_clean[col] = (
        df_clean[col]
        .astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )

print("\n--- 2C. Unique Values After String Cleaning ---")
for col in cat_cols:
    print(f"{col}: {df_clean[col].unique().tolist()}")

# --- 2D. Data Types ---
expected_num_cols = [
    "Hours_Studied",
    "Attendance",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity",
    "Exam_Score",
]

for col in expected_num_cols:
    if df_clean[col].dtype == "object":
        df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")
        print(f"Converted '{col}' to numeric.")
    if df_clean[col].dtype == "float64" and (df_clean[col] % 1 == 0).all():
        df_clean[col] = df_clean[col].astype("int64")

print("\n--- 2D. Cleaned Data Types ---")
print(df_clean.dtypes)

# ==============================================================================
# STEP 3: STANDARDIZATION (Z-Score on a separate processed copy df_processed)
# ==============================================================================
df_processed = df_clean.copy()

num_features = [
    "Hours_Studied",
    "Attendance",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity",
]

print("\n--- 3. Z-Score Standardization ---")
for col in num_features:
    col_mean = np.mean(df_processed[col])
    col_std = np.std(df_processed[col], ddof=0)
    if col_std != 0:
        df_processed[f"{col}_Z"] = (df_processed[col] - col_mean) / col_std
        print(
            f"{col}_Z -> Mean: {df_processed[f'{col}_Z'].mean():.4f}, "
            f"Std: {np.std(df_processed[f'{col}_Z'], ddof=0):.4f}"
        )

# ==============================================================================
# STEP 4: DATA TRANSFORMATION
# ==============================================================================
print("\n--- 4. Data Transformation ---")

# Binary mapping using map()
binary_cols = ["Extracurricular_Activities", "Internet_Access", "Learning_Disabilities"]
binary_map = {"No": 0, "Yes": 1}
for col in binary_cols:
    if set(df_processed[col].unique()).issubset(binary_map.keys()):
        df_processed[col] = df_processed[col].map(binary_map)

# Ordered sentiment replacement using replace()
peer_map = {"Negative": 0, "Neutral": 1, "Positive": 2}
if set(df_processed["Peer_Influence"].unique()).issubset(peer_map.keys()):
    df_processed["Peer_Influence"] = (
        df_processed["Peer_Influence"].replace(peer_map).astype("int64")
    )

# Ordinal encoding for ordered categories
low_med_high_map = {"Low": 0, "Medium": 1, "High": 2}
ordinal_lmh_cols = [
    "Parental_Involvement",
    "Access_to_Resources",
    "Motivation_Level",
    "Family_Income",
    "Teacher_Quality",
]
for col in ordinal_lmh_cols:
    if set(df_processed[col].unique()).issubset(low_med_high_map.keys()):
        df_processed[col] = df_processed[col].map(low_med_high_map)

edu_map = {"High School": 0, "College": 1, "Postgraduate": 2}
if set(df_processed["Parental_Education_Level"].unique()).issubset(edu_map.keys()):
    df_processed["Parental_Education_Level"] = (
        df_processed["Parental_Education_Level"].map(edu_map)
    )

dist_map = {"Near": 0, "Moderate": 1, "Far": 2}
if set(df_processed["Distance_from_Home"].unique()).issubset(dist_map.keys()):
    df_processed["Distance_from_Home"] = df_processed["Distance_from_Home"].map(dist_map)

# One-hot encoding for nominal categories using get_dummies()
nominal_cols = ["School_Type", "Gender"]
df_processed = pd.get_dummies(
    df_processed, columns=nominal_cols, dtype=int, drop_first=False
)

# Skewness check & conditional log1p() transformation
all_num_cols = num_features + ["Exam_Score"]
for col in all_num_cols:
    skew_val = df_processed[col].skew()
    min_val = df_processed[col].min()
    print(f"{col} skewness: {skew_val:.4f}")
    if abs(skew_val) > 1.0 and min_val >= 0:
        df_processed[f"{col}_log1p"] = np.log1p(df_processed[col])
        print(
            f"  -> Applied np.log1p() -> new skewness: "
            f"{df_processed[f'{col}_log1p'].skew():.4f}"
        )

# ==============================================================================
# STEP 5: FINAL VALIDATION
# ==============================================================================
print("\n--- 5. Final Validation ---")
print("Final missing values count:", df_processed.isnull().sum().sum())
print("Final duplicate rows count:", df_processed.duplicated().sum())

print("\nFinal Data Types:")
print(df_processed.dtypes)

print("\nFinal Processed Dataset Preview:")
print(df_processed.head())

print("\n--- Original vs Cleaned vs Processed Comparison ---")
print(f"Original shape  : {df.shape} | Missing: {df.isnull().sum().sum()}")
print(f"Cleaned shape   : {df_clean.shape} | Missing: {df_clean.isnull().sum().sum()}")
print(f"Processed shape : {df_processed.shape} | Missing: {df_processed.isnull().sum().sum()}")

added_cols = [c for c in df_processed.columns if c not in df.columns]
removed_cols = [c for c in df.columns if c not in df_processed.columns]
print("Columns added   :", added_cols)
print("Nominal replaced:", removed_cols)
