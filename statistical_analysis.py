import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

DATASET_PATH = "StudentPerformanceFactors_processed.csv"
RESULTS_PATH = "statistical_analysis_results.txt"

lines_out = []


def log(text=""):
    print(text)
    lines_out.append(str(text))


# Load cleaned dataset (read-only)
df = pd.read_csv(DATASET_PATH)
num_cols = df.select_dtypes(include="number").columns.tolist()

# 1 & 2. Distribution of Exam_Score, Hours_Studied, and Attendance + 3 & 4. Mean/Median/Mode, Std, Range
log("=== 1-4. DISTRIBUTION, CENTRAL TENDENCY, STD & RANGE ===")
stats_rows = []
for col in num_cols:
    s = df[col]
    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)
    iqr = q3 - q1
    stats_rows.append({
        "Column": col,
        "Mean": round(s.mean(), 2),
        "Median": round(s.median(), 2),
        "Mode": s.mode().iloc[0],
        "Std_Dev": round(s.std(), 2),
        "Variance": round(s.var(), 2),
        "Min": s.min(),
        "Max": s.max(),
        "Range": s.max() - s.min(),
        "IQR": round(iqr, 2),
        "Skewness": round(s.skew(), 4),
        "Kurtosis": round(s.kurt(), 4),
    })

stats_df = pd.DataFrame(stats_rows)
log(stats_df.to_string(index=False))

# Detailed Exam_Score percentiles
log("\n=== EXAM_SCORE PERCENTILES ===")
percentiles = df["Exam_Score"].quantile([0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99])
log(percentiles)

# 5. Outlier detection using the IQR rule (do NOT delete outliers)
log("\n=== 5. OUTLIER DETECTION (IQR METHOD: Q1 - 1.5*IQR to Q3 + 1.5*IQR) ===")
outlier_rows = []
for col in num_cols:
    s = df[col]
    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    low_cnt = int((s < lower).sum())
    high_cnt = int((s > upper).sum())
    total_out = low_cnt + high_cnt
    outlier_rows.append({
        "Column": col,
        "Q1": q1,
        "Q3": q3,
        "IQR": iqr,
        "Lower_Bound": round(lower, 2),
        "Upper_Bound": round(upper, 2),
        "Low_Outliers": low_cnt,
        "High_Outliers": high_cnt,
        "Total_Outliers": total_out,
        "Outlier_Percent": round((total_out / len(df)) * 100, 2),
    })

outlier_df = pd.DataFrame(outlier_rows)
log(outlier_df.to_string(index=False))

# 6. Investigate Exam_Score values greater than 100
log("\n=== 6. INVESTIGATION: EXAM_SCORE > 100 ===")
over_100 = df[df["Exam_Score"] > 100]
log(f"Count of records with Exam_Score > 100: {len(over_100)}")
if len(over_100) > 0:
    log(over_100)

log("\nRecords with Exam_Score >= 98 (top tail inspection):")
log(df[df["Exam_Score"] >= 98].sort_values(by="Exam_Score", ascending=False)[
    ["Hours_Studied", "Attendance", "Previous_Scores", "Tutoring_Sessions", "Parental_Involvement", "Access_to_Resources", "Exam_Score"]
])

# 7. Correlation matrix for numerical columns
log("\n=== 7. PEARSON CORRELATION MATRIX (NUMERICAL COLUMNS) ===")
corr_matrix = df[num_cols].corr().round(4)
log(corr_matrix)

# 8. Correlations ranked with Exam_Score
log("\n=== 8. CORRELATIONS WITH EXAM_SCORE (RANKED) ===")
exam_corr = corr_matrix["Exam_Score"].drop("Exam_Score").sort_values(ascending=False)
log(exam_corr)

# Compare Exam_Score across key categorical factors (mean, median, std, count)
log("\n=== 8B. EXAM_SCORE BY CATEGORICAL FACTORS ===")
cat_cols = df.select_dtypes(exclude="number").columns.tolist()
cat_spreads = []
for col in cat_cols:
    grp = df.groupby(col)["Exam_Score"].agg(["count", "mean", "median", "std"]).round(2)
    spread = round(grp["mean"].max() - grp["mean"].min(), 2)
    best_cat = grp["mean"].idxmax()
    worst_cat = grp["mean"].idxmin()
    cat_spreads.append({
        "Factor": col,
        "Highest_Group": f"{best_cat} ({grp.loc[best_cat, 'mean']})",
        "Lowest_Group": f"{worst_cat} ({grp.loc[worst_cat, 'mean']})",
        "Mean_Gap": spread,
    })

cat_spreads_df = pd.DataFrame(cat_spreads).sort_values(by="Mean_Gap", ascending=False)
log(cat_spreads_df.to_string(index=False))

log("\nNote: Correlation and group differences show statistical associations, not causation.")

with open(RESULTS_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(lines_out) + "\n")

print(f"\nSaved statistical analysis results to {RESULTS_PATH}")
