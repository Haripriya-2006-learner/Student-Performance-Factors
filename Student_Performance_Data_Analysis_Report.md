# Student Performance Data Analytics Report

---

## 1. Project Title

**Exploratory, Manipulation, Statistical, and Visual Data Analysis of Student Performance Factors (`StudentPerformanceFactors`)**

---

## 2. Abstract

This project analyzes academic, behavioral, demographic, and environmental factors associated with student exam scores using the `StudentPerformanceFactors` dataset (`6,607` student records across `20` variables). Building upon a previously cleaned dataset (`StudentPerformanceFactors_processed.csv` with `0` missing values and `0` duplicates), the workflow executes structured dataset verification, Exploratory Data Analysis (EDA), Pandas data manipulation (selection, filtering, sorting, derived categorization, conditional updates, grouping, and aggregation), statistical diagnostics (central tendency, dispersion, IQR outlier detection, anomaly inspection, and Pearson correlation), and six publication-ready visualizations using Matplotlib and Seaborn. Results show that `Exam_Score` is tightly concentrated around a mean of `67.24` (`IQR: 65–69`), with `Attendance` (`r = 0.5811`) and `Hours_Studied` (`r = 0.4455`) exhibiting the strongest positive linear associations with exam performance, while `Access_to_Resources` (`1.89`-point mean gap) and `Parental_Involvement` (`1.73`-point mean gap) show the largest categorical group differences. In contrast, `School_Type` (`0.08`-point gap) and `Gender` (`0.01`-point gap) show virtually no average score difference.

---

## 3. Introduction

Understanding what drives academic achievement helps educators, parents, and institutions target support effectively. Student outcomes rarely depend on a single factor; instead, study habits, classroom attendance, prior academic preparation, resource availability, family support, and personal well-being interact together. Using Python's data analytics ecosystem—without machine learning models—this project systematically measures how each factor relates to final `Exam_Score` across `6,607` students.

---

## 4. Problem Statement

Educational datasets often combine numeric measurements (such as study hours and attendance percentages) with qualitative background factors (such as parental involvement, school type, and access to resources). Without systematic data manipulation, statistical checks, and visual exploration, it is difficult to identify which factors show meaningful associations with exam scores, whether outliers or boundary anomalies exist, and which student subgroups demonstrate higher or lower average performance.

---

## 5. Project Objectives

1. Verify the integrity of the already cleaned dataset (`StudentPerformanceFactors_processed.csv`).
2. Perform comprehensive Exploratory Data Analysis (EDA) across all `20` variables.
3. Apply core Pandas data manipulation operations: column selection, row filtering, sorting, derived column creation, conditional updates on a working copy, grouping, and multi-function aggregation.
4. Conduct statistical analysis including central tendency, spread, IQR outlier detection, inspection of scores above `100`, and Pearson correlation analysis.
5. Build six clearly labeled Matplotlib and Seaborn visualizations (bar chart, pie chart, box plot, histogram, scatter plot, and correlation heatmap).
6. Synthesize data-backed analytical insights while strictly distinguishing statistical association from causation.

---

## 6. Dataset Description

- **Source File (Original):** `StudentPerformanceFactors.csv` (`6,607` rows × `20` columns)
- **Analysis Input (Cleaned):** `StudentPerformanceFactors_processed.csv` (`6,607` rows × `20` columns)
- **Feature Breakdown:** `7` numerical columns (`int64`) and `13` categorical columns (`str`)

| Category | Columns | Count | Data Type |
| :--- | :--- | ---: | :--- |
| **Numerical Features** | `Hours_Studied`, `Attendance`, `Sleep_Hours`, `Previous_Scores`, `Tutoring_Sessions`, `Physical_Activity` | 6 | `int64` |
| **Numerical Target** | `Exam_Score` | 1 | `int64` |
| **Ordinal Categorical** | `Parental_Involvement`, `Access_to_Resources`, `Motivation_Level`, `Family_Income`, `Teacher_Quality`, `Peer_Influence`, `Parental_Education_Level`, `Distance_from_Home` | 8 | `str` |
| **Binary / Nominal Categorical** | `Extracurricular_Activities`, `Internet_Access`, `Learning_Disabilities`, `School_Type`, `Gender` | 5 | `str` |

---

## 7. Tools and Technologies Used

| Tool / Library | Purpose in Project |
| :--- | :--- |
| **Python (`3.14.3`, via `py`)** | Core programming language and script execution |
| **Pandas** | Dataset loading, verification, EDA, manipulation, grouping, aggregation, and correlation |
| **Matplotlib** | Chart canvas creation, figure sizing, titles, axis labels, and PNG export |
| **Seaborn** | Statistical visualizations (bar plot, box plot, histogram with KDE, regression scatter plot, heatmap) |

*(Note: Scikit-learn and machine learning algorithms were intentionally excluded per project scope.)*

---

## 8. Data Cleaning Summary

Data cleaning was completed prior to this analysis workflow without modifying the original `StudentPerformanceFactors.csv` file:

- **Original Dataset Shape:** `6,607` rows × `20` columns (`236` missing values total across 4 categorical columns; `0` missing in numerical columns).
- **Missing Value Imputation (Mode):**
  - `Access_to_Resources` (`1` missing) → imputed with mode `'Medium'` (`3,318` occurrences)
  - `Teacher_Quality` (`78` missing) → imputed with mode `'Medium'` (`3,925` occurrences)
  - `Parental_Education_Level` (`90` missing) → imputed with mode `'High School'` (`3,223` occurrences)
  - `Distance_from_Home` (`67` missing) → imputed with mode `'Near'` (`3,884` occurrences)
- **Duplicate Check:** `0` duplicate rows found; `0` rows removed.
- **Formatting & Types:** All `13` categorical columns had clean capitalization and no extra whitespace; all `7` numerical columns were verified as `int64`.
- **Preservation of Original Scales:** Numerical standardization and numeric encoding were not forced onto `StudentPerformanceFactors_processed.csv`, preserving human-readable units and category labels for EDA and visualization.
- **Phase 1 Re-Verification (`verify_dataset.py`):** Confirmed `(6607, 20)` shape, `0` missing values, `0` duplicate rows, `7` `int64` columns, and `13` `str` columns.

---

## 9. Exploratory Data Analysis

EDA was executed via `eda_analysis.py` and recorded in `eda_results.txt`.

### 9.1 Numerical Summary Statistics (`n = 6,607`)

| Column | Mean | Median | Mode | Std Dev | Min | 25% | 75% | Max | Range |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Hours_Studied` | 19.98 | 20.0 | 20 | 5.99 | 1 | 16.0 | 24.0 | 44 | 43 |
| `Attendance` | 79.98 | 80.0 | 67 | 11.55 | 60 | 70.0 | 90.0 | 100 | 40 |
| `Sleep_Hours` | 7.03 | 7.0 | 7 | 1.47 | 4 | 6.0 | 8.0 | 10 | 6 |
| `Previous_Scores` | 75.07 | 75.0 | 66 | 14.40 | 50 | 63.0 | 88.0 | 100 | 50 |
| `Tutoring_Sessions` | 1.49 | 1.0 | 1 | 1.23 | 0 | 1.0 | 2.0 | 8 | 8 |
| `Physical_Activity` | 2.97 | 3.0 | 3 | 1.03 | 0 | 2.0 | 4.0 | 6 | 6 |
| `Exam_Score` | 67.24 | 67.0 | 68 | 3.89 | 55 | 65.0 | 69.0 | 101 | 46 |

### 9.2 Categorical Frequency Highlights (`value_counts()`)

- **Support & Motivation:** Around half of students fall into the `Medium` tier for `Parental_Involvement` (`50.89%`), `Access_to_Resources` (`50.23%`), and `Motivation_Level` (`50.72%`), while `60.59%` report `Medium` `Teacher_Quality`.
- **Demographics & Infrastructure:** `69.59%` attend `Public` schools (`4,598`) vs. `30.41%` `Private` (`2,009`); `57.73%` are `Male` (`3,814`) vs. `42.27%` `Female` (`2,793`); `92.45%` have `Internet_Access` (`6,108`); `89.48%` have no `Learning_Disabilities` (`5,912`).
- **Home Background:** `40.44%` report `Low` `Family_Income`, `40.35%` `Medium`, and `19.21%` `High`; `50.14%` have `High School` `Parental_Education_Level`; `59.80%` live `Near` school.

---

## 10. Data Manipulation

All seven manipulation steps were implemented in `data_manipulation.py` (results saved to `data_manipulation_results.txt`) without altering the original or cleaned CSV files:

1. **Column Selection:** Selected single column `df["Hours_Studied"]` (Series, length `6,607`) and multi-column subset `df[["Hours_Studied", "Attendance", "Exam_Score"]]` (DataFrame, `6,607 × 3`).
2. **Row Filtering:**
   - Students with `Attendance > 80`: **`3,184` students** (`48.19%`).
   - Students with `Exam_Score > 80`: **`43` students** (`0.65%`).
3. **Sorting:** Sorted `Exam_Score` ascending (lowest: row `1101`, `Exam_Score = 55`, `Hours_Studied = 3`, `Attendance = 62`) and descending (highest: row `1525`, `Exam_Score = 101`, `Hours_Studied = 27`, `Attendance = 98`).
4. **Derived Columns (Working Copy `df_work`):**
   - `Study_Hours_Category`: `Low (<15 hrs)` (`1,190`), `Moderate (15-24 hrs)` (`3,955`), `High (25+ hrs)` (`1,462`).
   - `Attendance_Category`: `Low (<70%)` (`1,573`), `Moderate (70-89%)` (`3,288`), `High (90%+)` (`1,746`).
   - `Score_Difference`: `Exam_Score - Previous_Scores`.
5. **Conditional Value Updates (Separate Copy `df_updated`):**
   - Created `Support_Status`: `On Track` (`5,031`), `Needs Support` (`Exam_Score < 65`: `1,452`), `High Achiever` (`Exam_Score >= 75`: `124`).
   - Flagged `420` students with `Low` motivation who studied `25+` hours/week as `'Low (High Study Effort)'`.
6. **Grouping (`groupby()` Mean `Exam_Score`) & 7. Aggregations (`count`, `mean`, `sum`, `min`, `max`):**

| Grouping Factor | Category | Count | Mean `Exam_Score` | Sum | Min | Max |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `Parental_Involvement` | High | 1,908 | 68.09 | 129,921 | 57 | 100 |
| `Parental_Involvement` | Medium | 3,362 | 67.10 | 225,584 | 55 | 97 |
| `Parental_Involvement` | Low | 1,337 | 66.36 | 88,721 | 56 | 101 |
| `Motivation_Level` | High | 1,319 | 67.70 | 89,302 | 57 | 98 |
| `Motivation_Level` | Medium | 3,351 | 67.33 | 225,625 | 55 | 100 |
| `Motivation_Level` | Low | 1,937 | 66.75 | 129,299 | 57 | 101 |
| `School_Type` | Private | 2,009 | 67.29 | 135,181 | 56 | 100 |
| `School_Type` | Public | 4,598 | 67.21 | 309,045 | 55 | 101 |
| `Gender` | Female | 2,793 | 67.24 | 187,815 | 57 | 101 |
| `Gender` | Male | 3,814 | 67.23 | 256,411 | 55 | 99 |
| `Study_Hours_Category` | High (25+ hrs) | 1,462 | 69.66 | 101,836 | 61 | 101 |
| `Study_Hours_Category` | Moderate (15-24 hrs) | 3,955 | 67.10 | 265,370 | 58 | 100 |
| `Study_Hours_Category` | Low (<15 hrs) | 1,190 | 64.72 | 77,020 | 55 | 99 |

*(Note: `Attendance_Category` group averages were `High (90%+) = 70.14`, `Moderate (70-89%) = 67.14`, and `Low (<70%) = 64.21`.)*

---

## 11. Statistical Analysis

Statistical diagnostics were run via `statistical_analysis.py` (saved in `statistical_analysis_results.txt`):

### 11.1 Distribution, Skewness, and IQR Outliers

- **`Exam_Score`:** Mean (`67.24`), Median (`67.0`), and Mode (`68`) lie within 1 point, but Skewness = **`1.6448`** and Kurtosis = **`10.5754`**, reflecting a narrow central band (`IQR = 4.0`, `65.0` to `69.0`; 99th percentile = `76.0`) combined with a thin upper tail reaching `101`.
- **IQR Outlier Detection (`Q1 - 1.5*IQR` to `Q3 + 1.5*IQR`):**
  - `Exam_Score`: Bounds `[59.0, 75.0]` flagged **`104` values** (`28` low `< 59`, `76` high `> 75`, `1.57%`).
  - `Hours_Studied`: Bounds `[4.0, 36.0]` flagged **`43` values** (`21` low, `22` high, `0.65%`).
  - `Tutoring_Sessions`: Bounds `[-0.5, 3.5]` flagged **`430` high values** (`6.51%`).
  - `Attendance`, `Sleep_Hours`, `Previous_Scores`, and `Physical_Activity` had **`0` IQR outliers**.
- **Outlier Retention Decision:** Outliers were **not deleted**. Because `Exam_Score` has a narrow IQR (`4.0`), legitimate top-performing students scoring `76–100` appear as IQR outliers yet reflect strong study and attendance habits.

### 11.2 Investigation of `Exam_Score > 100`

- Exactly **1 record** (row index `1525`) exceeds `100`, with `Exam_Score = 101`.
- Student profile at index `1525`: `Hours_Studied = 27`, `Attendance = 98`, `Previous_Scores = 93`, `Tutoring_Sessions = 5`, `Teacher_Quality = High`, `Family_Income = High`, `Peer_Influence = Positive`, `Internet_Access = No`, `Gender = Female`.
- **Assessment:** This single record is plausible as a top performer with extra credit or a minor scoring-cap overflow above 100. It should be verified with the data provider rather than automatically deleted.

### 11.3 Pearson Correlations with `Exam_Score`

| Variable | Pearson `r` with `Exam_Score` | Strength / Direction |
| :--- | ---: | :--- |
| `Attendance` | `0.5811` | Strongest positive linear association |
| `Hours_Studied` | `0.4455` | Moderate positive linear association |
| `Previous_Scores` | `0.1751` | Weak positive association |
| `Tutoring_Sessions` | `0.1565` | Weak positive association |
| `Physical_Activity` | `0.0278` | Negligible positive association |
| `Sleep_Hours` | `-0.0170` | Negligible linear association |

---

## 12. Data Visualization

All six charts were generated by `visualization.py` and saved inside `charts/`.

### 12.1 Bar Chart — Average Exam Score by Parental Involvement Level
![Average Exam Score by Parental Involvement Level](charts/01_bar_parental_involvement_exam_score.png)
- **What it represents:** Compares mean `Exam_Score` across `Low`, `Medium`, and `High` `Parental_Involvement`.
- **Actual Observation:** Average score increases step-by-step from `66.36` (`Low`) to `67.10` (`Medium`) to `68.09` (`High`), a total difference of `1.73` points.

### 12.2 Pie Chart — Student Distribution by Parental Involvement Level
![Student Distribution by Parental Involvement Level](charts/02_pie_parental_involvement_distribution.png)
- **What it represents:** Shows the share of the `6,607` students in each `Parental_Involvement` group.
- **Actual Observation:** `Medium` accounts for just over half of all students (`50.89%`, `3,362`), followed by `High` (`28.88%`, `1,908`) and `Low` (`20.24%`, `1,337`).

### 12.3 Box Plot — Distribution and Potential Outliers of Exam Score
![Box Plot of Exam Score](charts/03_boxplot_exam_score.png)
- **What it represents:** Displays quartiles, median, whiskers, and statistical outliers for `Exam_Score`.
- **Actual Observation:** The middle 50% box sits tightly between `65` and `69` (median `67`), whiskers extend from `59` to `75`, and `104` outlier dots appear (`28` below `59` and `76` spanning `76` to `101`).

### 12.4 Histogram — Distribution of Exam Scores Across All Students
![Distribution of Exam Scores Across All Students](charts/04_histogram_exam_score.png)
- **What it represents:** Plots student frequency across `Exam_Score` bins with a smoothed density (KDE) curve and vertical reference lines for Mean (`67.24`) and Median (`67.0`).
- **Actual Observation:** Nearly all students cluster symmetrically between `60` and `75`, while a sparse right tail pulls skewness to `1.6448`.

### 12.5 Scatter Plot — Relationship Between Hours Studied and Exam Score
![Relationship Between Hours Studied and Exam Score](charts/05_scatter_hours_studied_exam_score.png)
- **What it represents:** Plots every student's weekly `Hours_Studied` against `Exam_Score` along with a linear trendline (`r = 0.4455`).
- **Actual Observation:** Scores trend upward as `Hours_Studied` increases from `1` to `44`, though individual high-scoring points (`80–101`) appear across both moderate (`14–21`) and high (`25–31`) study hours.

### 12.6 Correlation Heatmap — Numerical Variables
![Correlation Heatmap of Numerical Variables](charts/06_correlation_heatmap.png)
- **What it represents:** Visualizes pairwise Pearson correlations among all seven numerical variables.
- **Actual Observation:** `Attendance` (`0.58`) and `Hours_Studied` (`0.45`) stand out in warm tones against `Exam_Score`, whereas correlations among all six input features themselves remain essentially `0` (`-0.02` to `0.02`).

---

## 13. Key Findings and Insights

1. **`Attendance` is the strongest numerical correlate with `Exam_Score` (`r = 0.5811`):** Students with `90%+` attendance average `70.14` compared to `64.21` for those below `70%` (`5.93`-point gap).
2. **`Hours_Studied` has a moderate positive association (`r = 0.4455`):** Students studying `25+` hours/week average `69.66` vs. `64.72` for those studying `< 15` hours/week (`4.94`-point gap).
3. **`Access_to_Resources` and `Parental_Involvement` lead categorical differences:** `High` resource access averages `68.09` vs. `66.20` for `Low` (`1.89`-point gap), and `High` parental involvement averages `68.09` vs. `66.36` for `Low` (`1.73`-point gap).
4. **`School_Type` and `Gender` show negligible group differences:** `Private` (`67.29`) vs. `Public` (`67.21`) differs by `0.08` points, and `Female` (`67.24`) vs. `Male` (`67.23`) differs by `0.01` points.
5. **High-score tail and single `> 100` anomaly:** Only `43` students (`0.65%`) scored above `80`, and one student (index `1525`) scored `101`, driving positive skewness (`1.6448`) while 50% of students scored `65–69`.
6. **Input features are largely independent of one another:** Near-zero inter-feature correlations (`-0.0224` to `0.0248`) show that attendance, study hours, sleep, and prior scores vary independently in this dataset.

---

## 14. Conclusion

Across `6,607` student records in `StudentPerformanceFactors_processed.csv`, consistent class `Attendance` (`r = 0.5811`) and weekly `Hours_Studied` (`r = 0.4455`) show the strongest positive associations with `Exam_Score`, supported by `Access_to_Resources`, `Parental_Involvement`, `Parental_Education_Level`, `Peer_Influence`, and absence of `Learning_Disabilities`. Meanwhile, `School_Type` and `Gender` show minimal average score differences. Because observational analysis identifies statistical patterns rather than causal proof, these findings highlight priority areas—attendance consistency, study habits, and resource/family support—for academic follow-up.

---

## 15. Limitations

1. **Observational Data (No Causation):** Correlation and group-mean comparisons cannot establish that changing one variable directly causes higher exam scores.
2. **Tight Score Compression:** Most `Exam_Score` values fall within `65–69` (`std = 3.89`), limiting spread across many categorical subgroups.
3. **Single Score Above 100:** One record (`Exam_Score = 101`) exceeds a 100-point scale and lacks metadata explaining whether extra credit was included.
4. **Linear Correlation Only:** Pearson `r` measures linear relationships and would not capture non-linear patterns (for example, optimal mid-range `Sleep_Hours`).
5. **Imputed Categorical Values:** `236` missing categorical entries (`3.57%` of rows if non-overlapping, or at most `1.36%` in any single column) were mode-imputed prior to analysis.

---

## 16. Future Scope

1. **Multi-Factor Cross-Tabulation:** Examine combined interactions (e.g., `Attendance_Category` × `Study_Hours_Category` × `Access_to_Resources`) to see how combined high-support factors align with top exam scores.
2. **Non-Linear & Stratified Analysis:** Test Spearman rank correlation or group `Sleep_Hours` and `Tutoring_Sessions` into bands to check for non-linear patterns.
3. **Domain Audit of Edge Cases:** Confirm with the dataset source whether `Exam_Score = 101` reflects bonus credit or a data-entry boundary issue.
4. **Predictive Modeling (Separate ML Phase):** If permitted in a future stage, evaluate regression models to quantify combined feature variance explained (`R^2`).
