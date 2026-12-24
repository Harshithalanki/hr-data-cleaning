HR Data Collection & Cleaning

Week 1 task of the HR Data Analyst Internship (Delhi): collect and prepare HR data for analysis.

Objective

Create a realistic HR dataset, import it, clean it and validate it so that it is structured and ready for further analysis.

Dataset

The dataset is simulated with Python. It contains 1,000 employees (plus 25 deliberate duplicate rows) and 16 columns:

employee_id, name, age, gender, department, job_role, city, education, years_experience, join_date, monthly_salary, performance_rating, job_satisfaction, overtime, attrition, email

Data-quality problems were added on purpose so that cleaning could be practised: missing values, duplicates, mixed date formats, inconsistent text, salary stored as text, and invalid values.

Files
File	Description
generate_hr_data.py	Generates the messy raw dataset
hr_data_raw.csv	Raw data before cleaning (1,025 rows)
clean_hr_data.py	Cleans and validates the data
hr_data_clean.csv	Cleaned data (1,000 rows)
How to run
bash
pip install pandas numpy
python generate_hr_data.py   # creates hr_data_raw.csv
python clean_hr_data.py      # creates hr_data_clean.csv

It also works in Google Colab: upload the scripts and run them with !python <file name>.

Cleaning steps
Inspected shape, data types, missing values and duplicates
Removed duplicate rows
Standardized text (department, gender, city, attrition) by fixing case, spaces and spellings
Converted join_date from mixed text formats to a proper date
Converted monthly_salary from text (e.g. Rs. 46,000) to a number
Replaced invalid values (age, experience, rating, salary) with blanks
Filled missing values: median for numbers (salary by department), "Unknown" for categories, regenerated missing emails
Validated the result and saved the cleaned file
Results
Check	Before	After
Rows	1,025	1,000
Duplicate rows	25	0
Missing values	244	0
Invalid values	20	0
join_date type	text	datetime
monthly_salary type	text	integer
Tools

Python, pandas, NumPy, Google Colab

Author

Harshitha Lanki - GitHub
