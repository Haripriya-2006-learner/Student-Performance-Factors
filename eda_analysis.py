import pandas as pd

# Display all columns cleanly without truncation
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

DATASET_PATH = "StudentPerformanceFactors_processed.csv"
RESULTS_PATH = "eda_results.txt"

lines_out = []


def log(text=""):
    print(text)
    lines_out.append(str(text))


# Load the cleaned dataset (read-only; do not modify it)
df = pd.read_csv(DATASET_PATH)

# 1. Display first 5 rows
log("=== 1. FIRST 5 ROWS ===")
log(df.head())

# 2. Display last 5 rows
log("\n=== 2. LAST 5 ROWS ===")
log(df.tail())

# 3. Display dataset shape
log("\n=== 3. DATASET SHAPE ===")
log(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# 4. Display column names
log("\n=== 4. COLUMN NAMES ===")
log(df.columns.tolist())

# 5. Display data types
log("\n=== 5. DATA TYPES ===")
log(df.dtypes)

# 6. Separate numerical and categorical columns
num_cols = df.select_dtypes(include="number").columns.tolist()
cat_cols = df.select_dtypes(exclude="number").columns.tolist()

log("\n=== 6. SEPARATED COLUMNS ===")
log(f"Numerical columns ({len(num_cols)}): {num_cols}")
log(f"Categorical columns ({len(cat_cols)}): {cat_cols}")

# 7. Generate descriptive statistics
log("\n=== 7. DESCRIPTIVE STATISTICS (NUMERICAL) ===")
log(df[num_cols].describe().round(2))

log("\n=== 7B. DESCRIPTIVE STATISTICS (CATEGORICAL) ===")
log(df[cat_cols].describe())

# 8. Calculate mean, median, and mode for numerical columns
log("\n=== 8. MEAN, MEDIAN, AND MODE (NUMERICAL COLUMNS) ===")
central_tendency = pd.DataFrame({
    "Mean": df[num_cols].mean().round(2),
    "Median": df[num_cols].median().round(2),
    "Mode": [", ".join(map(str, df[c].mode().tolist())) for c in num_cols],
})
log(central_tendency)

# 9. Find minimum and maximum values
log("\n=== 9. MINIMUM AND MAXIMUM VALUES (NUMERICAL COLUMNS) ===")
min_max_df = pd.DataFrame({
    "Min": df[num_cols].min(),
    "Max": df[num_cols].max(),
    "Range (Max - Min)": df[num_cols].max() - df[num_cols].min(),
})
log(min_max_df)

# 10. Analyze categorical columns using value_counts()
log("\n=== 10. CATEGORICAL VALUE COUNTS ===")
for col in cat_cols:
    vc = df[col].value_counts()
    pct = (df[col].value_counts(normalize=True) * 100).round(2)
    summary = pd.DataFrame({"Count": vc, "Percent (%)": pct})
    log(f"\n-- {col} --")
    log(summary)

# Save execution results to a text file
with open(RESULTS_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(lines_out) + "\n")

print(f"\nSaved EDA results to {RESULTS_PATH}")
