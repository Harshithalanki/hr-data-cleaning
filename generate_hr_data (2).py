"""
Simulated HR dataset generator (with intentional data-quality problems).
Requires: pandas, numpy   ->   pip install pandas numpy
Output:   hr_data_raw.csv  (messy, for you to clean)
"""

import random
import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

N = 1000  # number of employees

# ---------- Reference lists ----------
first_names = ["Aarav", "Vivaan", "Aditya", "Arjun", "Rohan", "Karthik", "Rahul", "Siddharth",
               "Ananya", "Diya", "Priya", "Sneha", "Kavya", "Meera", "Isha", "Harshitha",
               "Lakshmi", "Pooja", "Neha", "Divya", "Suresh", "Ramesh", "Anil", "Vijay"]
last_names = ["Sharma", "Verma", "Reddy", "Naidu", "Patel", "Gupta", "Singh", "Kumar",
              "Rao", "Iyer", "Nair", "Mehta", "Das", "Joshi", "Chowdary", "Yadav"]

departments = {
    "Sales":       ["Sales Executive", "Sales Manager", "Account Executive"],
    "HR":          ["HR Executive", "HR Manager", "Recruiter"],
    "IT":          ["Software Engineer", "Data Analyst", "System Administrator", "IT Manager"],
    "Finance":     ["Accountant", "Financial Analyst", "Finance Manager"],
    "Marketing":   ["Marketing Executive", "Content Strategist", "Marketing Manager"],
    "Operations":  ["Operations Executive", "Operations Manager", "Logistics Coordinator"],
}
salary_range = {  # monthly salary in INR (min, max)
    "Sales": (25000, 90000), "HR": (28000, 85000), "IT": (40000, 160000),
    "Finance": (35000, 120000), "Marketing": (30000, 100000), "Operations": (25000, 95000),
}
cities = ["Delhi", "Mumbai", "Bengaluru", "Hyderabad", "Chennai", "Pune", "Kolkata"]
education_levels = ["High School", "Bachelor's", "Master's", "PhD"]

# ---------- Build clean data first ----------
rows = []
for i in range(1, N + 1):
    dept = random.choice(list(departments))
    role = random.choice(departments[dept])
    age = int(np.clip(np.random.normal(33, 8), 21, 60))
    join_year_max = 2025
    years_exp = max(0, min(age - 21, int(np.random.exponential(6))))
    join_date = pd.Timestamp("2015-01-01") + pd.Timedelta(days=random.randint(0, 365 * 10))
    lo, hi = salary_range[dept]
    salary = int(random.uniform(lo, hi) // 500 * 500)
    attrition = np.random.choice(["Yes", "No"], p=[0.16, 0.84])

    rows.append({
        "employee_id": f"EMP{i:04d}",
        "name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "age": age,
        "gender": random.choice(["Male", "Female"]),
        "department": dept,
        "job_role": role,
        "city": random.choice(cities),
        "education": random.choice(education_levels),
        "years_experience": years_exp,
        "join_date": join_date,
        "monthly_salary": salary,
        "performance_rating": random.choice([1, 2, 3, 4, 5]),
        "job_satisfaction": random.choice([1, 2, 3, 4]),
        "overtime": random.choice(["Yes", "No"]),
        "attrition": attrition,
        "email": None,
    })

df = pd.DataFrame(rows)
df["email"] = (df["name"].str.lower().str.replace(" ", ".", regex=False)
               + df["employee_id"].str[-4:] + "@company.com")

# ---------- Inject realistic messiness ----------
# 1) Mixed date formats (stored as text)
formats = ["%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y", "%m-%d-%Y"]
df["join_date"] = [d.strftime(random.choice(formats)) for d in df["join_date"]]

# 2) Inconsistent text (case / spaces / spelling)
idx = df.sample(frac=0.08).index
df.loc[idx, "department"] = df.loc[idx, "department"].str.upper()
idx = df.sample(frac=0.06).index
df.loc[idx, "department"] = df.loc[idx, "department"].apply(lambda x: f"  {x} ")
idx = df.sample(frac=0.05).index
df.loc[idx, "gender"] = df.loc[idx, "gender"].map({"Male": "M", "Female": "F"})
idx = df.sample(frac=0.05).index
df.loc[idx, "city"] = df.loc[idx, "city"].str.lower()
idx = df.sample(frac=0.03).index
df.loc[idx, "city"] = "Bangalore"            # same city, different name
idx = df.sample(frac=0.04).index
df.loc[idx, "attrition"] = df.loc[idx, "attrition"].map({"Yes": "yes", "No": "N"})

# 3) Missing values
for col, frac in [("age", 0.04), ("monthly_salary", 0.05), ("education", 0.06),
                  ("performance_rating", 0.03), ("email", 0.04), ("city", 0.02)]:
    df.loc[df.sample(frac=frac).index, col] = np.nan

# 4) Salary stored as text with symbols for some rows
idx = df[df["monthly_salary"].notna()].sample(frac=0.05).index
df["monthly_salary"] = df["monthly_salary"].astype("object")
df.loc[idx, "monthly_salary"] = df.loc[idx, "monthly_salary"].apply(lambda x: f"Rs. {int(x):,}")

# 5) Outliers / invalid values
df.loc[df.sample(n=6).index, "age"] = random.choice([5, 150, 999, -3])
df.loc[df.sample(n=5).index, "years_experience"] = -2
df["monthly_salary"] = df["monthly_salary"].astype("object")
df.loc[df.sample(n=4).index, "monthly_salary"] = 9999999
df.loc[df.sample(n=5).index, "performance_rating"] = 9

# 6) Duplicate rows
dupes = df.sample(n=25)
df = pd.concat([df, dupes], ignore_index=True)

# 7) Shuffle so duplicates are not sitting at the bottom
df = df.sample(frac=1, random_state=1).reset_index(drop=True)

# ---------- Save ----------
df.to_csv("hr_data_raw.csv", index=False)
print(f"Saved hr_data_raw.csv with {df.shape[0]} rows and {df.shape[1]} columns")
print("\nPreview:")
print(df.head(10).to_string())
print("\nMissing values per column:")
print(df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())
