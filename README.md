HR Data Analysis Project

HR Data Analyst Internship (Delhi), Weeks 1 and 2.

Week 1: simulate, clean and validate an HR dataset
Week 2: statistical analysis of the cleaned data, with visualizations and hypothesis tests
Dataset

Simulated HR data for 1,000 employees with 16 columns: employee_id, name, age, gender, department, job_role, city, education, years_experience, join_date, monthly_salary, performance_rating, job_satisfaction, overtime, attrition, email.

The raw file has 25 duplicate rows and deliberate quality problems (missing values, mixed date formats, inconsistent text, text salaries, invalid values) so that cleaning could be practised.

Files
File	Week	Description
generate_hr_data.py	1	Generates the messy raw dataset
hr_data_raw.csv	1	Raw data before cleaning (1,025 rows)
clean_hr_data.py	1	Cleans and validates the data
hr_data_clean.csv	1	Cleaned data (1,000 rows)
analyze_hr_data.py	2	Descriptive and inferential statistics, charts, Excel export
hr_analysis_results.xlsx	2	Raw statistical outputs and summaries (7 sheets)
charts/	2	9 visualizations (PNG)
How to run
bash
pip install pandas numpy scipy matplotlib openpyxl
python generate_hr_data.py   # creates hr_data_raw.csv
python clean_hr_data.py      # creates hr_data_clean.csv
python analyze_hr_data.py    # creates charts/ and hr_analysis_results.xlsx

It also works in Google Colab: upload the files and run each script with !python <file name>.

Week 1: Data cleaning
Inspected shape, data types, missing values and duplicates
Removed duplicate rows
Standardized text (department, gender, city, attrition)
Converted join_date and monthly_salary to proper data types
Replaced invalid values and filled missing values (medians, "Unknown", rebuilt emails)
Validated the result and saved the cleaned file
Check	Before	After
Rows	1,025	1,000
Duplicate rows	25	0
Missing values	244	0
Invalid values	20	0
Week 2: Statistical analysis

Descriptive statistics: mean, median, mode, standard deviation, variance, IQR, skewness and kurtosis for age, experience, salary, performance rating and job satisfaction, plus department summaries.

Visualizations: histograms, box plot, scatter plot, bar charts, hiring trend line and a correlation heatmap.

Anomaly detection: outliers found with the IQR rule.

Inferential statistics:

Question	Method
Is performance related to salary, experience, satisfaction or age?	Pearson and Spearman correlation
Does salary differ across departments?	One-way ANOVA, Kruskal-Wallis
Is there a salary difference between genders?	Welch t-test
Is attrition linked to overtime or department?	Chi-square test
Do leavers and stayers differ in performance?	Mann-Whitney U
Is salary normally distributed?	Shapiro-Wilk
Key findings
Salary is right-skewed (mean 69,833 vs median 65,500) and differs strongly by department (ANOVA p < 0.001). IT pays the most and Sales and HR the least.
Attrition is 14.8% overall, highest in IT (19.5%) and Finance (19.2%), lowest in Operations (9.3%).
Performance rating is not related to salary, experience or age.
Overtime and gender show no significant effect on attrition or salary.
Since 15 tests were run, only the salary-by-department result stays significant after a Bonferroni correction.

The data is simulated with random values, so many relationships are weak by design.

Tools

Python, pandas, NumPy, SciPy, Matplotlib, openpyxl, Google Colab

Author

Harshitha Lanki - GitHub
