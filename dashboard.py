"""Optional Streamlit version of the dashboard (requires `pip install streamlit`)."""
import os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Performance Analytics", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "StudentPerformanceFactors_processed.csv"))

st.title("Student Performance Data Analytics Dashboard")
st.caption("Powered by StudentPerformanceFactors_processed.csv (6,607 rows x 20 columns)")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Rows", f"{df.shape[0]:,}")
c2.metric("Columns", df.shape[1])
c3.metric("Missing Values", int(df.isnull().sum().sum()))
c4.metric("Duplicates", int(df.duplicated().sum()))

tab1, tab2, tab3, tab4 = st.tabs([
    "Dataset Explorer", "Visualizations (6 Charts)", "Analysis Outputs", "Final Report"
])

with tab1:
    min_att = st.slider("Min Attendance (%)", 60, 100, 60)
    min_score = st.slider("Min Exam Score", 55, 101, 55)
    filtered = df[(df["Attendance"] >= min_att) & (df["Exam_Score"] >= min_score)]
    st.write(f"Matching students: {len(filtered):,} | Average Exam_Score: {filtered['Exam_Score'].mean():.2f}")
    st.dataframe(filtered.head(100), use_container_width=True)

with tab2:
    chart_files = [
        ("1. Bar Chart: Average Exam Score by Parental Involvement", "01_bar_parental_involvement_exam_score.png"),
        ("2. Pie Chart: Parental Involvement Distribution", "02_pie_parental_involvement_distribution.png"),
        ("3. Box Plot: Exam Score Distribution & Outliers", "03_boxplot_exam_score.png"),
        ("4. Histogram: Exam Score Frequency & KDE", "04_histogram_exam_score.png"),
        ("5. Scatter Plot: Hours Studied vs Exam Score", "05_scatter_hours_studied_exam_score.png"),
        ("6. Correlation Heatmap: Numerical Variables", "06_correlation_heatmap.png"),
    ]
    for title, fname in chart_files:
        st.subheader(title)
        st.image(os.path.join(BASE_DIR, "charts", fname), use_container_width=True)

with tab3:
    for fname in ["eda_results.txt", "data_manipulation_results.txt", "statistical_analysis_results.txt"]:
        st.subheader(fname)
        with open(os.path.join(BASE_DIR, fname), "r", encoding="utf-8") as f:
            st.code(f.read(), language="text")

with tab4:
    with open(os.path.join(BASE_DIR, "Student_Performance_Data_Analysis_Report.md"), "r", encoding="utf-8") as f:
        st.markdown(f.read())
