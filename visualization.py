import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Set clean visual style
sns.set_theme(style="whitegrid")

DATASET_PATH = "StudentPerformanceFactors_processed.csv"
CHARTS_DIR = "charts"
os.makedirs(CHARTS_DIR, exist_ok=True)

df = pd.read_csv(DATASET_PATH)

# ------------------------------------------------------------------------------
# 1. Bar Chart: Average Exam_Score by Parental_Involvement
# ------------------------------------------------------------------------------
order_lmh = ["Low", "Medium", "High"]
bar_data = (
    df.groupby("Parental_Involvement")["Exam_Score"]
    .mean()
    .reindex(order_lmh)
    .reset_index()
)

plt.figure(figsize=(8, 5))
ax = sns.barplot(
    data=bar_data,
    x="Parental_Involvement",
    y="Exam_Score",
    hue="Parental_Involvement",
    palette=["#e07a5f", "#3d405b", "#2a9d8f"],
    legend=False,
)
plt.title("Average Exam Score by Parental Involvement Level", fontsize=13, fontweight="bold")
plt.xlabel("Parental Involvement Level", fontsize=11)
plt.ylabel("Average Exam Score", fontsize=11)
plt.ylim(60, 72)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f", padding=3, fontsize=10, fontweight="bold")

plt.tight_layout()
chart1_path = os.path.join(CHARTS_DIR, "01_bar_parental_involvement_exam_score.png")
plt.savefig(chart1_path, dpi=150)
plt.close()

# ------------------------------------------------------------------------------
# 2. Pie Chart: Distribution of Parental_Involvement
# ------------------------------------------------------------------------------
pie_counts = df["Parental_Involvement"].value_counts().reindex(["Medium", "High", "Low"])
pie_labels = [f"{k} ({v:,})" for k, v in pie_counts.items()]

plt.figure(figsize=(7, 6))
plt.pie(
    pie_counts.values,
    labels=pie_labels,
    autopct="%1.2f%%",
    startangle=140,
    colors=["#457b9d", "#2a9d8f", "#e76f51"],
    wedgeprops={"edgecolor": "white", "linewidth": 1.5},
)
plt.title("Student Distribution by Parental Involvement Level (n = 6,607)", fontsize=13, fontweight="bold")
plt.tight_layout()
chart2_path = os.path.join(CHARTS_DIR, "02_pie_parental_involvement_distribution.png")
plt.savefig(chart2_path, dpi=150)
plt.close()

# ------------------------------------------------------------------------------
# 3. Box Plot: Distribution and Outliers of Exam_Score
# ------------------------------------------------------------------------------
plt.figure(figsize=(8, 4.5))
sns.boxplot(
    x=df["Exam_Score"],
    color="#4ea8de",
    flierprops={"marker": "o", "markersize": 4, "markerfacecolor": "#e63946", "alpha": 0.6},
)
plt.title("Box Plot of Exam Score (Distribution and Potential Outliers)", fontsize=13, fontweight="bold")
plt.xlabel("Exam Score", fontsize=11)
plt.tight_layout()
chart3_path = os.path.join(CHARTS_DIR, "03_boxplot_exam_score.png")
plt.savefig(chart3_path, dpi=150)
plt.close()

# ------------------------------------------------------------------------------
# 4. Histogram: Distribution of Exam_Score
# ------------------------------------------------------------------------------
mean_score = df["Exam_Score"].mean()
median_score = df["Exam_Score"].median()

plt.figure(figsize=(8.5, 5))
sns.histplot(df["Exam_Score"], bins=25, kde=True, color="#264653", edgecolor="white")
plt.axvline(mean_score, color="#e63946", linestyle="--", linewidth=2, label=f"Mean = {mean_score:.2f}")
plt.axvline(median_score, color="#2a9d8f", linestyle="-.", linewidth=2, label=f"Median = {median_score:.1f}")
plt.title("Distribution of Exam Scores Across All Students", fontsize=13, fontweight="bold")
plt.xlabel("Exam Score", fontsize=11)
plt.ylabel("Number of Students (Frequency)", fontsize=11)
plt.legend()
plt.tight_layout()
chart4_path = os.path.join(CHARTS_DIR, "04_histogram_exam_score.png")
plt.savefig(chart4_path, dpi=150)
plt.close()

# ------------------------------------------------------------------------------
# 5. Scatter Plot: Hours_Studied vs Exam_Score
# ------------------------------------------------------------------------------
corr_hours = df["Hours_Studied"].corr(df["Exam_Score"])

plt.figure(figsize=(8.5, 5.5))
sns.regplot(
    data=df,
    x="Hours_Studied",
    y="Exam_Score",
    scatter_kws={"alpha": 0.35, "s": 22, "color": "#1d3557"},
    line_kws={"color": "#e63946", "linewidth": 2, "label": f"Trendline (r = {corr_hours:.4f})"},
)
plt.title("Relationship Between Hours Studied and Exam Score", fontsize=13, fontweight="bold")
plt.xlabel("Hours Studied (per Week)", fontsize=11)
plt.ylabel("Exam Score", fontsize=11)
plt.legend()
plt.tight_layout()
chart5_path = os.path.join(CHARTS_DIR, "05_scatter_hours_studied_exam_score.png")
plt.savefig(chart5_path, dpi=150)
plt.close()

# ------------------------------------------------------------------------------
# 6. Correlation Heatmap: Numerical Columns
# ------------------------------------------------------------------------------
num_cols = df.select_dtypes(include="number").columns.tolist()
corr_matrix = df[num_cols].corr()

plt.figure(figsize=(9, 7))
sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    linewidths=0.5,
    square=True,
)
plt.title("Correlation Heatmap of Numerical Variables", fontsize=13, fontweight="bold")
plt.xlabel("Variables", fontsize=11)
plt.ylabel("Variables", fontsize=11)
plt.tight_layout()
chart6_path = os.path.join(CHARTS_DIR, "06_correlation_heatmap.png")
plt.savefig(chart6_path, dpi=150)
plt.close()

print("Successfully saved all 6 charts:")
for p in [chart1_path, chart2_path, chart3_path, chart4_path, chart5_path, chart6_path]:
    print(" -", p)
