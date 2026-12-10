import pandas as pd

DATASET_PATH = "StudentPerformanceFactors_processed.csv"

df = pd.read_csv(DATASET_PATH)

print("=== PHASE 1: CLEANED DATASET VERIFICATION ===")
print("1. Shape (rows, columns):", df.shape)
print("2. Column names:", df.columns.tolist())

missing_total = int(df.isnull().sum().sum())
print("3. Total missing values:", missing_total)
print("   Missing values per column:")
print(df.isnull().sum())

dup_total = int(df.duplicated().sum())
print("4. Total duplicate rows:", dup_total)

num_cols = df.select_dtypes(include="number").columns.tolist()
cat_cols = df.select_dtypes(exclude="number").columns.tolist()
print(f"5. Numerical columns ({len(num_cols)}): {num_cols}")
print(f"6. Categorical columns ({len(cat_cols)}): {cat_cols}")
print("7. Data types:")
print(df.dtypes)

if missing_total == 0 and dup_total == 0 and df.shape == (6607, 20):
    print("\nSTATUS: Dataset is verified clean (6,607 rows, 20 columns, 0 missing, 0 duplicates) and ready for analysis.")
else:
    print("\nSTATUS: Attention needed - unexpected shape, missing values, or duplicates detected.")

try:
    import docx  # noqa: F401
    print("Optional library check: python-docx IS installed.")
except ImportError:
    print("Optional library check: python-docx is NOT installed.")
