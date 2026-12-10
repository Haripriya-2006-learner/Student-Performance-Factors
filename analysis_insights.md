# Student Performance Data Analysis and Insights

**Dataset:** `StudentPerformanceFactors_processed.csv` (`6,607` students, `20` variables, `0` missing values, `0` duplicates)  
**Note on Interpretation:** All relationships reported below represent statistical **associations and observed patterns** in the dataset, not proof of cause-and-effect.

---

## 1. Important Factors Associated with `Exam_Score`

Among all numerical and categorical variables examined, the factors showing the strongest positive associations with `Exam_Score` are:

- **Numerical Factors (Pearson Correlation `r` with `Exam_Score`):**
  1. `Attendance`: `r = 0.5811` (strongest linear association in the dataset)
  2. `Hours_Studied`: `r = 0.4455` (moderate positive association)
  3. `Previous_Scores`: `r = 0.1751` (weak positive association)
  4. `Tutoring_Sessions`: `r = 0.1565` (weak positive association)
  5. `Physical_Activity`: `r = 0.0278` (negligible association)
  6. `Sleep_Hours`: `r = -0.0170` (negligible linear association)

- **Categorical Factors (Largest Mean Score Gaps):**
  1. `Access_to_Resources`: `High` (`68.09`) vs. `Low` (`66.20`) — gap of **`1.89` points**
  2. `Parental_Involvement`: `High` (`68.09`) vs. `Low` (`66.36`) — gap of **`1.73` points**
  3. `Learning_Disabilities`: `No` (`67.35`) vs. `Yes` (`66.27`) — gap of **`1.08` points**
  4. `Parental_Education_Level`: `Postgraduate` (`67.97`) vs. `High School` (`66.90`) — gap of **`1.07` points**
  5. `Peer_Influence`: `Positive` (`67.62`) vs. `Negative` (`66.56`) — gap of **`1.06` points**

---

## 2. Relationship Between `Hours_Studied` and `Exam_Score`

- `Hours_Studied` shows a **moderate positive correlation** (`r = 0.4455`) with `Exam_Score`.
- On average, students study `19.98` hours per week (median `20.0`, mode `20`, range `1` to `44` hours).
- Grouping students into study-hour tiers highlights a clear upward progression in average `Exam_Score`:
  - **Low (`< 15` hrs/week, `1,190` students):** mean `Hours_Studied = 11.24`, mean `Exam_Score = 64.72` (min `55`, max `99`)
  - **Moderate (`15–24` hrs/week, `3,955` students):** mean `Hours_Studied = 19.63`, mean `Exam_Score = 67.10` (min `58`, max `100`)
  - **High (`25+` hrs/week, `1,462` students):** mean `Hours_Studied = 28.03`, mean `Exam_Score = 69.66` (min `61`, max `101`)
- The mean exam score difference between the **High** and **Low** study-hour groups is **`4.94` points**, and the scatter plot trendline confirms a steady upward slope despite high individual variation.

---

## 3. Relationship Between `Attendance` and `Exam_Score`

- `Attendance` exhibits the **strongest linear association** with `Exam_Score` among all numerical columns (`r = 0.5811`).
- Student attendance ranges from `60%` to `100%`, with a mean of `79.98%` and median of `80.0%`.
- Filtering students with `Attendance > 80%` captures **`3,184` students** (`48.19%` of the dataset).
- Comparing derived attendance categories reveals the largest group-level exam score spread in the dataset:
  - **Low (`< 70%`, `1,573` students):** mean `Exam_Score = 64.21`
  - **Moderate (`70–89%`, `3,288` students):** mean `Exam_Score = 67.14`
  - **High (`90%+`, `1,746` students):** mean `Exam_Score = 70.14`
- Students in the **High (`90%+`)** attendance group average **`5.93` points higher** than those in the **Low (`< 70%`)** attendance group.

---

## 4. Differences Across Parental Involvement Levels

- Student distribution by `Parental_Involvement`:
  - `Medium`: `3,362` students (`50.89%`)
  - `High`: `1,908` students (`28.88%`)
  - `Low`: `1,337` students (`20.24%`)
- Average `Exam_Score` rises steadily with higher parental involvement:
  - `High`: mean **`68.09`** (min `57`, max `100`)
  - `Medium`: mean **`67.10`** (min `55`, max `97`)
  - `Low`: mean **`66.36`** (min `56`, max `101`)
- Students with `High` parental involvement average **`1.73` points higher** than students with `Low` parental involvement.

---

## 5. Differences Across Motivation Levels

- Student distribution by `Motivation_Level`:
  - `Medium`: `3,351` students (`50.72%`)
  - `Low`: `1,937` students (`29.32%`)
  - `High`: `1,319` students (`19.96%`)
- Average `Exam_Score` increases modestly across motivation tiers:
  - `High`: mean **`67.70`** (min `57`, max `98`)
  - `Medium`: mean **`67.33`** (min `55`, max `100`)
  - `Low`: mean **`66.75`** (min `57`, max `101`)
- The mean difference between `High` and `Low` motivation is **`0.95` points**, indicating a consistent upward pattern alongside a smaller gap than attendance, study hours, resources, or parental involvement.
- Additionally, in our conditional working check, `420` students reported `Low` motivation yet still studied `25+` hours per week.

---

## 6. Differences Across School Types

- Student distribution by `School_Type`:
  - `Public`: `4,598` students (`69.59%`)
  - `Private`: `2,009` students (`30.41%`)
- Average `Exam_Score` is virtually identical across both school types:
  - `Private`: mean **`67.29`** (min `56`, max `100`)
  - `Public`: mean **`67.21`** (min `55`, max `101`)
- With a gap of just **`0.08` points**, `School_Type` shows almost no practical association with average exam performance in this dataset.

---

## 7. Other Meaningful Patterns in the Dataset

1. **Tight Concentration & Right-Skewed Tail in `Exam_Score`:**
   - Although `Exam_Score` spans from `55` to `101` (range `46`), the middle 50% of students (IQR) fall within **`65` to `69`** (IQR = `4.0`, std = `3.89`).
   - Only `43` out of `6,607` students (`0.65%`) scored above `80`, giving `Exam_Score` strong positive skewness (`1.6448`) and high kurtosis (`10.5754`), with `104` IQR-flagged points (`28` below `59` and `76` above `75`).
2. **Single `Exam_Score > 100` Observation:**
   - Exactly **1 record** (row index `1525`) has `Exam_Score = 101` (alongside `Hours_Studied = 27`, `Attendance = 98`, `Previous_Scores = 93`, `Tutoring_Sessions = 5`, `Teacher_Quality = High`, `Family_Income = High`, and `Peer_Influence = Positive`). Rather than deleting it automatically, this value should be flagged for grading-scale verification (e.g., extra credit vs. entry overflow).
3. **Near-Zero Gender Difference:**
   - Average scores for `Female` (`67.24`, `n = 2,793`) and `Male` (`67.23`, `n = 3,814`) students differ by only **`0.01` points**.
4. **Independence Among Numerical Predictors:**
   - Pairwise correlations among all six numerical input variables (`Hours_Studied`, `Attendance`, `Sleep_Hours`, `Previous_Scores`, `Tutoring_Sessions`, `Physical_Activity`) are all near zero (between `-0.0224` and `0.0248`), meaning students with high attendance do not necessarily study more hours, and vice versa.
5. **Supportive Home & Learning Environment Patterns:**
   - Higher `Family_Income` (`High = 67.84` vs. `Low = 66.85`), closer `Distance_from_Home` (`Near = 67.49` vs. `Far = 66.46`), `Internet_Access` (`Yes = 67.29` vs. `No = 66.54`), `Teacher_Quality` (`High = 67.68` vs. `Low = 66.75`), and `Extracurricular_Activities` (`Yes = 67.44` vs. `No = 66.93`) are all associated with slightly higher average exam scores.
