"""
Week 2: Statistical exploration of the cleaned HR dataset.
Input:   hr_data_clean.csv  (created by clean_hr_data.py)
Outputs: charts/*.png            (visualizations)
         hr_analysis_results.xlsx (raw statistical outputs + data summaries)
Requires: pandas, numpy, scipy, matplotlib, openpyxl
          pip install pandas numpy scipy matplotlib openpyxl
"""

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

os.makedirs("charts", exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False})
ALPHA = 0.05

df = pd.read_csv("hr_data_clean.csv", parse_dates=["join_date"])
df["join_year"] = df["join_date"].dt.year
df["left_company"] = (df["attrition"] == "Yes").astype(int)
print("Loaded:", df.shape)

numeric_cols = ["age", "years_experience", "monthly_salary", "performance_rating", "job_satisfaction"]

# =====================================================================
# 1. DESCRIPTIVE STATISTICS
# =====================================================================
desc = pd.DataFrame({
    "count": df[numeric_cols].count(),
    "mean": df[numeric_cols].mean(),
    "median": df[numeric_cols].median(),
    "mode": [df[c].mode()[0] for c in numeric_cols],
    "std_dev": df[numeric_cols].std(),
    "variance": df[numeric_cols].var(),
    "min": df[numeric_cols].min(),
    "Q1": df[numeric_cols].quantile(0.25),
    "Q3": df[numeric_cols].quantile(0.75),
    "max": df[numeric_cols].max(),
    "IQR": df[numeric_cols].quantile(0.75) - df[numeric_cols].quantile(0.25),
    "skewness": df[numeric_cols].skew(),
    "kurtosis": df[numeric_cols].kurt(),
}).round(2)
print("\n=== Descriptive statistics ===")
print(desc)

# Categorical distributions
cat_tables = []
for c in ["department", "gender", "education", "city", "overtime", "attrition"]:
    t = df[c].value_counts().rename("count").to_frame()
    t["percent"] = (t["count"] / len(df) * 100).round(1)
    t.insert(0, "column", c)
    cat_tables.append(t.reset_index().rename(columns={c: "value"}))
cat_summary = pd.concat(cat_tables, ignore_index=True)

# Department summary
dept_summary = df.groupby("department").agg(
    employees=("employee_id", "count"),
    avg_age=("age", "mean"),
    avg_experience=("years_experience", "mean"),
    avg_salary=("monthly_salary", "mean"),
    median_salary=("monthly_salary", "median"),
    avg_performance=("performance_rating", "mean"),
    avg_satisfaction=("job_satisfaction", "mean"),
    attrition_rate_pct=("left_company", lambda s: s.mean() * 100),
).round(2).reset_index()
print("\n=== Department summary ===")
print(dept_summary)

# =====================================================================
# 2. ANOMALY DETECTION (IQR rule)
# =====================================================================
outlier_rows = []
for c in ["monthly_salary", "age", "years_experience"]:
    q1, q3 = df[c].quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    n_out = int(((df[c] < low) | (df[c] > high)).sum())
    outlier_rows.append({"column": c, "lower_bound": round(low, 1), "upper_bound": round(high, 1),
                         "outliers_found": n_out})
outliers = pd.DataFrame(outlier_rows)
print("\n=== Outliers (IQR rule) ===")
print(outliers)

# =====================================================================
# 3. VISUALIZATIONS
# =====================================================================
def save(name):
    plt.tight_layout()
    plt.savefig(f"charts/{name}.png")
    plt.close()

# 3.1 Histogram - salary
plt.figure(figsize=(7, 4))
plt.hist(df["monthly_salary"], bins=30, color="#4472C4", edgecolor="white")
plt.axvline(df["monthly_salary"].mean(), color="red", linestyle="--", label="Mean")
plt.axvline(df["monthly_salary"].median(), color="green", linestyle="--", label="Median")
plt.title("Distribution of Monthly Salary"); plt.xlabel("Monthly salary (INR)"); plt.ylabel("Employees")
plt.legend(); save("01_salary_histogram")

# 3.2 Histogram - age
plt.figure(figsize=(7, 4))
plt.hist(df["age"], bins=20, color="#ED7D31", edgecolor="white")
plt.title("Distribution of Employee Age"); plt.xlabel("Age"); plt.ylabel("Employees")
save("02_age_histogram")

# 3.3 Box plot - salary by department
order = df.groupby("department")["monthly_salary"].median().sort_values().index
plt.figure(figsize=(8, 4.5))
plt.boxplot([df.loc[df["department"] == d, "monthly_salary"] for d in order])
plt.xticks(range(1, len(order) + 1), order)
plt.title("Monthly Salary by Department"); plt.ylabel("Monthly salary (INR)")
save("03_salary_by_department_boxplot")

# 3.4 Scatter - experience vs salary
plt.figure(figsize=(7, 4.5))
plt.scatter(df["years_experience"], df["monthly_salary"], alpha=0.4, color="#4472C4", s=14)
m, b = np.polyfit(df["years_experience"], df["monthly_salary"], 1)
xs = np.linspace(df["years_experience"].min(), df["years_experience"].max(), 50)
plt.plot(xs, m * xs + b, color="red", label="Trend line")
plt.title("Years of Experience vs Monthly Salary"); plt.xlabel("Years of experience"); plt.ylabel("Monthly salary (INR)")
plt.legend(); save("04_experience_vs_salary_scatter")

# 3.5 Attrition rate by department
att = df.groupby("department")["left_company"].mean().mul(100).sort_values()
plt.figure(figsize=(7, 4))
bars = plt.barh(att.index, att.values, color="#C00000")
for bar, v in zip(bars, att.values):
    plt.text(v + 0.3, bar.get_y() + bar.get_height() / 2, f"{v:.1f}%", va="center")
plt.title("Attrition Rate by Department"); plt.xlabel("Attrition rate (%)")
save("05_attrition_by_department")

# 3.6 Attrition by overtime
ot = df.groupby("overtime")["left_company"].mean().mul(100)
plt.figure(figsize=(5, 4))
plt.bar(ot.index, ot.values, color=["#70AD47", "#C00000"][: len(ot)])
for i, v in enumerate(ot.values):
    plt.text(i, v + 0.3, f"{v:.1f}%", ha="center")
plt.title("Attrition Rate by Overtime"); plt.ylabel("Attrition rate (%)"); plt.xlabel("Overtime")
save("06_attrition_by_overtime")

# 3.7 Performance rating distribution
pr = df["performance_rating"].value_counts().sort_index()
plt.figure(figsize=(6, 4))
plt.bar(pr.index.astype(str), pr.values, color="#7030A0")
plt.title("Performance Rating Distribution"); plt.xlabel("Rating"); plt.ylabel("Employees")
save("07_performance_rating_distribution")

# 3.8 Hiring trend by year
hires = df.groupby("join_year").size()
plt.figure(figsize=(7, 4))
plt.plot(hires.index, hires.values, marker="o", color="#2E75B6")
plt.title("Number of Employees Joined per Year"); plt.xlabel("Join year"); plt.ylabel("Employees")
save("08_hiring_trend")

# 3.9 Correlation heatmap
corr = df[numeric_cols + ["left_company"]].corr()
plt.figure(figsize=(7, 5.5))
im = plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(im, fraction=0.046)
plt.xticks(range(len(corr)), corr.columns, rotation=45, ha="right")
plt.yticks(range(len(corr)), corr.columns)
for i in range(len(corr)):
    for j in range(len(corr)):
        plt.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)
plt.title("Correlation Matrix"); save("09_correlation_heatmap")

# =====================================================================
# 4. INFERENTIAL STATISTICS (hypothesis tests)
# =====================================================================
tests = []

def add_test(name, h0, test, stat, p, note=""):
    tests.append({
        "test": name, "null_hypothesis": h0, "method": test,
        "statistic": round(float(stat), 4), "p_value": round(float(p), 4),
        "significant_at_5pct": "Yes" if p < ALPHA else "No",
        "interpretation": ("Reject H0: " if p < ALPHA else "Fail to reject H0: ") + note,
    })

# 4.1 Correlation of performance rating with other metrics (Pearson + Spearman)
for c in ["monthly_salary", "years_experience", "job_satisfaction", "age"]:
    r, p = stats.pearsonr(df["performance_rating"], df[c])
    add_test(f"Performance vs {c}", "No linear correlation", "Pearson correlation", r, p,
             f"r = {r:.3f} ({'significant' if p < ALPHA else 'no significant'} linear relationship)")
    rho, p2 = stats.spearmanr(df["performance_rating"], df[c])
    add_test(f"Performance vs {c} (rank)", "No monotonic relationship", "Spearman correlation", rho, p2,
             f"rho = {rho:.3f}")

# 4.2 Salary differs across departments (one-way ANOVA + Kruskal-Wallis)
groups = [g["monthly_salary"].values for _, g in df.groupby("department")]
f, p = stats.f_oneway(*groups)
add_test("Salary across departments", "All department mean salaries are equal", "One-way ANOVA", f, p,
         "average salary differs between departments" if p < ALPHA else "no evidence salaries differ")
h, p = stats.kruskal(*groups)
add_test("Salary across departments (non-parametric)", "Salary distributions are the same",
         "Kruskal-Wallis", h, p, "confirms the ANOVA result" if p < ALPHA else "no difference found")

# 4.3 Gender pay difference (Welch t-test)
male = df.loc[df["gender"] == "Male", "monthly_salary"]
female = df.loc[df["gender"] == "Female", "monthly_salary"]
t, p = stats.ttest_ind(male, female, equal_var=False)
add_test("Salary: male vs female", "Mean salary is equal for both genders", "Welch t-test", t, p,
         f"mean male {male.mean():,.0f} vs female {female.mean():,.0f}")

# 4.4 Overtime vs attrition (chi-square)
ct = pd.crosstab(df["overtime"], df["attrition"])
chi2, p, dof, _ = stats.chi2_contingency(ct)
add_test("Attrition vs overtime", "Attrition is independent of overtime", "Chi-square test", chi2, p,
         "overtime is associated with attrition" if p < ALPHA else "no association found")

# 4.5 Department vs attrition (chi-square)
ct2 = pd.crosstab(df["department"], df["attrition"])
chi2, p, dof, _ = stats.chi2_contingency(ct2)
add_test("Attrition vs department", "Attrition is independent of department", "Chi-square test", chi2, p,
         "attrition differs by department" if p < ALPHA else "no association found")

# 4.6 Performance of leavers vs stayers (Mann-Whitney U)
stay = df.loc[df["attrition"] == "No", "performance_rating"]
leave = df.loc[df["attrition"] == "Yes", "performance_rating"]
u, p = stats.mannwhitneyu(stay, leave, alternative="two-sided")
add_test("Performance: stayers vs leavers", "Performance distributions are the same", "Mann-Whitney U", u, p,
         f"median stayers {stay.median()} vs leavers {leave.median()}")

# 4.7 Normality of salary (Shapiro-Wilk on a sample)
w, p = stats.shapiro(df["monthly_salary"].sample(500, random_state=1))
add_test("Normality of salary", "Salary is normally distributed", "Shapiro-Wilk", w, p,
         "salary is not normally distributed" if p < ALPHA else "salary looks normal")

tests_df = pd.DataFrame(tests)
print("\n=== Hypothesis tests ===")
print(tests_df[["test", "method", "statistic", "p_value", "significant_at_5pct"]].to_string(index=False))

# =====================================================================
# 5. EXPORT EVERYTHING TO EXCEL
# =====================================================================
with pd.ExcelWriter("hr_analysis_results.xlsx", engine="openpyxl") as writer:
    desc.reset_index().rename(columns={"index": "variable"}).to_excel(writer, sheet_name="Descriptive_Stats", index=False)
    cat_summary.to_excel(writer, sheet_name="Categorical_Summary", index=False)
    dept_summary.to_excel(writer, sheet_name="Department_Summary", index=False)
    outliers.to_excel(writer, sheet_name="Outliers", index=False)
    corr.round(3).reset_index().rename(columns={"index": "variable"}).to_excel(writer, sheet_name="Correlation_Matrix", index=False)
    tests_df.to_excel(writer, sheet_name="Hypothesis_Tests", index=False)
    df.drop(columns=["join_year", "left_company"]).to_excel(writer, sheet_name="Analyzed_Data", index=False)
    for ws in writer.sheets.values():
        for col in ws.columns:
            width = max(len(str(c.value)) if c.value is not None else 0 for c in col[:200]) + 2
            ws.column_dimensions[col[0].column_letter].width = min(width, 60)

print("\nSaved: hr_analysis_results.xlsx and 9 charts in the charts/ folder")
