HR Data Analytics Project (4-Week Internship)

Project for the HR Data Analyst Internship (Delhi), 30 Nov 2026 to 28 Dec 2026. It covers the full analytics workflow on an HR dataset: data preparation, statistical analysis, dashboarding and predictive modeling.

Week	Task	Main output
1	Data collection and preparation	Simulated raw dataset, cleaned dataset
2	Statistical analysis	Descriptive statistics, hypothesis tests, 9 charts, Excel results
3	Visualization and reporting	Interactive HR dashboard
4	Predictive analytics	Attrition prediction model and evaluation
Dataset

Simulated HR data for 1,000 employees with 16 columns: employee_id, name, age, gender, department, job_role, city, education, years_experience, join_date, monthly_salary, performance_rating, job_satisfaction, overtime, attrition, email.

The raw file has 25 duplicate rows and deliberate quality problems (missing values, mixed date formats, inconsistent text, text salaries, invalid values) so that cleaning could be practised. The data is simulated with random values, so findings show the method and not facts about a real company.

Repository files
File	Week	Description
generate_hr_data.py	1	Generates the messy raw dataset
hr_data_raw.csv	1	Raw data (1,025 rows)
clean_hr_data.py	1	Cleans and validates the data
hr_data_clean.csv	1	Cleaned data (1,000 rows), used by all later weeks
analyze_hr_data.py	2	Descriptive and inferential statistics, charts, Excel export
hr_analysis_results.xlsx	2	Statistical outputs and summaries (7 sheets)
charts/	2	9 analysis charts (PNG)
build_dashboard.py	3	Builds the dashboard from the cleaned data
hr_dashboard.html	3	Interactive dashboard (open in any browser)
train_attrition_model.py	4	Trains and evaluates the attrition models
attrition_model.pkl	4	Final saved model
model_results.xlsx	4	Model metrics, tuning results and feature importance
model_charts/	4	6 model evaluation charts (PNG)
How to run
bash
pip install pandas numpy scipy matplotlib openpyxl scikit-learn joblib
python generate_hr_data.py        # Week 1: creates hr_data_raw.csv
python clean_hr_data.py           # Week 1: creates hr_data_clean.csv
python analyze_hr_data.py         # Week 2: creates charts/ and hr_analysis_results.xlsx
python build_dashboard.py         # Week 3: creates hr_dashboard.html
python train_attrition_model.py   # Week 4: creates attrition_model.pkl, model_results.xlsx, model_charts/

Run the scripts in this order. They also work in Google Colab with !python <file name>. Random seeds are fixed, so results are reproducible.

Week 1: Data collection and cleaning

Steps: inspected the data, removed duplicates, standardized text, converted dates and salaries to proper types, replaced invalid values, filled missing values (medians, "Unknown", rebuilt emails), and validated the result.

Check	Before	After
Rows	1,025	1,000
Duplicate rows	25	0
Missing values	244	0
Invalid values	20	0
Week 2: Statistical analysis
Descriptive statistics: mean, median, mode, standard deviation, IQR and skewness, plus department summaries and outlier detection.
Inferential tests: Pearson and Spearman correlation, ANOVA, Kruskal-Wallis, Welch t-test, chi-square, Mann-Whitney U and Shapiro-Wilk.
Findings: salary differs strongly by department (IT highest); overall attrition is 14.8%, highest in IT (19.5%) and Finance (19.2%); performance rating is unrelated to salary, experience or age; overtime and gender show no significant effect.
Caution: 15 tests were run, so only the salary-by-department result survives a Bonferroni correction.
Week 3: Dashboard

hr_dashboard.html is a single interactive file (plain SVG and JavaScript, no internet needed). It has 5 key metrics, 6 charts (salary by department, attrition by department, salary distribution, hiring trend, performance ratings, attrition by overtime) and a department filter. Each chart has labels, annotations and a plain-language explanation for non-technical HR readers.

Week 4: Predictive analytics
Question: can employee attrition be predicted from HR data?
Features: numeric and categorical HR metrics plus engineered tenure_years and salary_vs_dept; identifiers and the target were excluded to avoid leakage.
Method: stratified 80/20 train-test split; Baseline, Logistic Regression, Decision Tree and Random Forest tuned with 5-fold cross-validation on the training set only.
Evaluation: accuracy, precision, recall, F1, ROC-AUC, ROC curves, confusion matrix, permutation importance and a bootstrap confidence interval.
Result: the final model (Logistic Regression) has a test AUC of 0.46 (95% CI 0.34 to 0.59), so no model beat random guessing. This is expected because the simulated attrition is random, and it matches the Week 2 findings. The model should not be used for real HR decisions.
Tools

Python, pandas, NumPy, SciPy, scikit-learn, Matplotlib, openpyxl, JavaScript (SVG), Google Colab, Git/GitHub

Author

Harshitha Lanki - GitHub
