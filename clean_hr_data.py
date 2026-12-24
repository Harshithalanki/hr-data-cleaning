"""
HR data cleaning script.
Input:  hr_data_raw.csv   (created by generate_hr_data.py)
Output: hr_data_clean.csv
Requires: pandas, numpy
"""

import pandas as pd
import numpy as np

# ---------- 1. Load and inspect (BEFORE) ----------
df = pd.read_csv("hr_data_raw.csv")
raw_rows = len(df)
missing_before = int(df.isna().sum().sum())
dupes_before = int(df.duplicated().sum())

print("===== BEFORE CLEANING =====")
print("Shape:", df.shape)
print("Duplicate rows:", dupes_before)
print("Total missing values:", missing_before)
print(df.isna().sum())
df.info()

# ---------- 2. Remove duplicates ----------
df = df.drop_duplicates()

# ---------- 3. Standardize text ----------
dept_map = {"sales": "Sales", "hr": "HR", "it": "IT",
            "finance": "Finance", "marketing": "Marketing", "operations": "Operations"}
df["department"] = df["department"].str.strip().str.lower().map(dept_map)

df["gender"] = df["gender"].str.strip().replace({"M": "Male", "F": "Female"})
df["city"] = df["city"].str.strip().str.title().replace({"Bangalore": "Bengaluru"})
df["attrition"] = df["attrition"].str.strip().str.lower().map(
    {"yes": "Yes", "y": "Yes", "no": "No", "n": "No"})

# ---------- 4. Fix dates ----------
def parse_date(x):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y", "%m-%d-%Y"):
        try:
            return pd.to_datetime(x, format=fmt)
        except (ValueError, TypeError):
            pass
    return pd.NaT

df["join_date"] = df["join_date"].apply(parse_date)

# ---------- 5. Fix salary (text -> number) ----------
df["monthly_salary"] = (df["monthly_salary"].astype(str)
                        .str.replace("Rs.", "", regex=False)
                        .str.replace(",", "", regex=False)
                        .str.strip())
df["monthly_salary"] = pd.to_numeric(df["monthly_salary"], errors="coerce")

# ---------- 6. Handle invalid values (set to NaN, then fill) ----------
invalid_age = int((~df["age"].between(18, 65) & df["age"].notna()).sum())
invalid_exp = int((df["years_experience"] < 0).sum())
invalid_rating = int((~df["performance_rating"].between(1, 5) & df["performance_rating"].notna()).sum())
invalid_salary = int((df["monthly_salary"] > 500000).sum())

df.loc[~df["age"].between(18, 65), "age"] = np.nan
df.loc[df["years_experience"] < 0, "years_experience"] = np.nan
df.loc[~df["performance_rating"].between(1, 5), "performance_rating"] = np.nan
df.loc[df["monthly_salary"] > 500000, "monthly_salary"] = np.nan

# ---------- 7. Fill missing values ----------
for c in ["age", "years_experience", "performance_rating"]:
    df[c] = df[c].fillna(df[c].median())

df["monthly_salary"] = df.groupby("department")["monthly_salary"].transform(
    lambda s: s.fillna(s.median()))

df["education"] = df["education"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")

m = df["email"].isna()
df.loc[m, "email"] = (df.loc[m, "name"].str.lower().str.replace(" ", ".", regex=False)
                      + df.loc[m, "employee_id"].str[-4:] + "@company.com")

for c in ["age", "years_experience", "performance_rating", "monthly_salary"]:
    df[c] = df[c].astype(int)

# ---------- 8. Validate (AFTER) ----------
assert df.duplicated().sum() == 0
assert df.isna().sum().sum() == 0
assert df["age"].between(18, 65).all()
assert df["performance_rating"].between(1, 5).all()
assert (df["years_experience"] >= 0).all()
assert df["employee_id"].is_unique

print("\n===== AFTER CLEANING =====")
print("Rows: before", raw_rows, "-> after", len(df))
print("Duplicates removed:", raw_rows - len(df))
print("Invalid values fixed -> age:", invalid_age, "| experience:", invalid_exp,
      "| rating:", invalid_rating, "| salary:", invalid_salary)
print("Missing values: before", missing_before, "-> after", int(df.isna().sum().sum()))
print("Departments:", sorted(df["department"].unique()))
print("Gender:", sorted(df["gender"].unique()))
print("Attrition:", sorted(df["attrition"].unique()))
print("Age range:", df["age"].min(), "-", df["age"].max())
print("Salary range:", df["monthly_salary"].min(), "-", df["monthly_salary"].max())
print(df.dtypes)

# ---------- 9. Save ----------
df.to_csv("hr_data_clean.csv", index=False)
print("\nSaved hr_data_clean.csv")
