import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

DATASET_PATH = "StudentPerformanceFactors_processed.csv"
RESULTS_PATH = "data_manipulation_results.txt"

lines_out = []


def log(text=""):
    print(text)
    lines_out.append(str(text))


# Load the cleaned dataset (read-only; original and cleaned CSV files stay unchanged)
df = pd.read_csv(DATASET_PATH)

# ==============================================================================
# STEP 1: COLUMN SELECTION
# ==============================================================================
hours_studied = df["Hours_Studied"]
log("=== Step 1: Selected Single Column (Hours_Studied) ===")
log(hours_studied)

selected_columns = df[["Hours_Studied", "Attendance", "Exam_Score"]]
log("\n=== Step 1: Selected Multiple Columns (Hours_Studied, Attendance, Exam_Score) ===")
log(selected_columns)

# ==============================================================================
# STEP 2: ROW FILTERING
# ==============================================================================
high_attendance = df[df["Attendance"] > 80]
log("\n=== Step 2: Students with Attendance > 80 ===")
log(high_attendance)
log(f"Total students with Attendance > 80: {len(high_attendance)}")

high_exam_score = df[df["Exam_Score"] > 80]
log("\n=== Step 2: Students with Exam_Score > 80 ===")
log(high_exam_score)
log(f"Total students with Exam_Score > 80: {len(high_exam_score)}")

# ==============================================================================
# STEP 3: SORTING
# ==============================================================================
sorted_asc = df.sort_values(by="Exam_Score", ascending=True)
log("\n=== Step 3: Students Sorted by Exam_Score (Ascending: Lowest to Highest) ===")
log(sorted_asc[["Hours_Studied", "Attendance", "Previous_Scores", "Exam_Score"]])

sorted_desc = df.sort_values(by="Exam_Score", ascending=False)
log("\n=== Step 3: Students Sorted by Exam_Score (Descending: Highest to Lowest) ===")
log(sorted_desc[["Hours_Studied", "Attendance", "Previous_Scores", "Exam_Score"]])

# ==============================================================================
# STEP 4: CREATING NEW COLUMNS (on a separate working DataFrame)
# ==============================================================================
df_work = df.copy()


def categorize_study_hours(hours):
    if hours < 15:
        return "Low (<15 hrs)"
    elif hours <= 24:
        return "Moderate (15-24 hrs)"
    else:
        return "High (25+ hrs)"


def categorize_attendance(att):
    if att < 70:
        return "Low (<70%)"
    elif att < 90:
        return "Moderate (70-89%)"
    else:
        return "High (90%+)"


df_work["Study_Hours_Category"] = df_work["Hours_Studied"].apply(categorize_study_hours)
df_work["Attendance_Category"] = df_work["Attendance"].apply(categorize_attendance)
df_work["Score_Difference"] = df_work["Exam_Score"] - df_work["Previous_Scores"]

log("\n=== Step 4: New Derived Columns Preview ===")
log(
    df_work[
        [
            "Hours_Studied",
            "Study_Hours_Category",
            "Attendance",
            "Attendance_Category",
            "Previous_Scores",
            "Exam_Score",
            "Score_Difference",
        ]
    ].head(10)
)
log("\nStudy_Hours_Category counts:")
log(df_work["Study_Hours_Category"].value_counts())
log("\nAttendance_Category counts:")
log(df_work["Attendance_Category"].value_counts())

# ==============================================================================
# STEP 5: UPDATING VALUES (in a separate working DataFrame only)
# ==============================================================================
df_updated = df_work.copy()

# Create a working status column and conditionally update it using .loc[]
df_updated["Support_Status"] = "On Track"
df_updated.loc[df_updated["Exam_Score"] < 65, "Support_Status"] = "Needs Support"
df_updated.loc[df_updated["Exam_Score"] >= 75, "Support_Status"] = "High Achiever"

# Also demonstrate conditionally updating an existing categorical copy column
df_updated["Motivation_Updated"] = df_updated["Motivation_Level"]
df_updated.loc[
    (df_updated["Motivation_Updated"] == "Low") & (df_updated["Hours_Studied"] >= 25),
    "Motivation_Updated",
] = "Low (High Study Effort)"

log("\n=== Step 5: Conditional Value Updates (in separate df_updated) ===")
log("Support_Status distribution:")
log(df_updated["Support_Status"].value_counts())
log("\nUpdated Motivation_Updated distribution:")
log(df_updated["Motivation_Updated"].value_counts())

# ==============================================================================
# STEP 6: GROUPING (groupby average Exam_Score across categorical factors)
# ==============================================================================
group_cols = [
    "Parental_Involvement",
    "Motivation_Level",
    "Gender",
    "School_Type",
    "Access_to_Resources",
    "Teacher_Quality",
    "Peer_Influence",
    "Internet_Access",
    "Learning_Disabilities",
    "Family_Income",
    "Parental_Education_Level",
    "Distance_from_Home",
    "Extracurricular_Activities",
]

log("\n=== Step 6: Grouping - Average Exam_Score by Category ===")
for col in group_cols:
    grouped_mean = df_work.groupby(col)["Exam_Score"].mean().round(2).sort_values(ascending=False)
    log(f"\n-- Average Exam_Score by {col} --")
    log(grouped_mean)

log("\n-- Average Exam_Score by Derived Study_Hours_Category --")
log(df_work.groupby("Study_Hours_Category")["Exam_Score"].mean().round(2).sort_values(ascending=False))

log("\n-- Average Exam_Score by Derived Attendance_Category --")
log(df_work.groupby("Attendance_Category")["Exam_Score"].mean().round(2).sort_values(ascending=False))

# ==============================================================================
# STEP 7: AGGREGATION (mean, sum, count, min, max)
# ==============================================================================
agg_cols = ["Parental_Involvement", "Motivation_Level", "Gender", "School_Type"]

log("\n=== Step 7: Group-Level Aggregations (count, mean, sum, min, max) ===")
for col in agg_cols:
    agg_df = df_work.groupby(col)["Exam_Score"].agg(["count", "mean", "sum", "min", "max"])
    agg_df["mean"] = agg_df["mean"].round(2)
    log(f"\n-- Exam_Score Aggregations by {col} --")
    log(agg_df)

log("\n-- Hours_Studied & Exam_Score Aggregations by Study_Hours_Category --")
study_agg = df_work.groupby("Study_Hours_Category")[["Hours_Studied", "Exam_Score"]].agg(
    ["count", "mean", "sum", "min", "max"]
).round(2)
log(study_agg)

# Save results without touching original or cleaned CSV files
with open(RESULTS_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(lines_out) + "\n")

print(f"\nSaved data manipulation results to {RESULTS_PATH}")
