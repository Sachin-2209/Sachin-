# Ex. No. 8 - Data Cleaning, Exploratory Data Analysis and Visualization
#             Using Pandas and Matplotlib
# Fixes:
#  * "from google.colab import files" only works inside Colab. The input CSV
#    (copied from the lab manual) is now created automatically if it is not
#    present, so the program runs in Colab, VS Code, IDLE, Jupyter, etc.
#  * Categorical columns are selected with exclude=np.number, which also works
#    on newer Pandas versions where text columns are no longer "object" dtype.
#  * pd.cut categories always show (including 0 counts) in a fixed order.
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

FILENAME = "experiment_8_student_performance.csv"

SAMPLE_ROWS = [
    ("S101", "Aarav", "CSE", 92, 88, 91),
    ("S102", "Diya", "ECE", 85, 76, 82),
    ("S103", "Kavin", "CSE", 78, 81, 79),
    ("S104", "Meera", "IT", 96, 93, 95),
    ("S105", "Arjun", "ECE", None, 72, 75),
    ("S106", "Nila", "CSE", 88, None, 86),
    ("S107", "Rohan", "IT", 74, 69, 71),
    ("S108", "Ishita", "CSE", 91, 90, None),
    ("S109", "Vikram", "ECE", 67, 73, 70),
    ("S110", "Ananya", "IT", 83, 85, 88),
    ("S111", "Kabir", "CSE", None, 78, 80),
    ("S112", "Tara", "ECE", 89, 87, 90),
    ("S113", "Aditya", "IT", 77, 74, 76),
    ("S114", "Sara", "CSE", 94, 96, 98),
    ("S115", "Neil", "ECE", 81, 79, 84),
    ("S116", "Maya", "IT", 86, 82, 85),
    ("S117", "Dev", "CSE", 72, 70, 74),
    ("S118", "Riya", "ECE", 90, 91, 93),
    ("S119", "Om", "IT", None, 68, 72),
    ("S120", "Zoya", "CSE", 87, 84, 89),
    ("S103", "Kavin", "CSE", 78, 81, 79),   # duplicate record
    ("S121", "Ira", None, 84, 80, 83),      # missing department
]
COLUMNS = ["Student_ID", "Name", "Department", "Attendance_Percentage",
           "Assignment_Score", "Exam_Score"]

if not os.path.exists(FILENAME):
    pd.DataFrame(SAMPLE_ROWS, columns=COLUMNS).to_csv(FILENAME, index=False)
    print(f"(Created sample input file: {FILENAME})\n")

df = pd.read_csv(FILENAME)

print("----- ORIGINAL DATASET -----")
print(df.head())
print("\nDataset Shape:", df.shape)

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# Handle missing numerical values (median imputation)
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values (mode imputation)
cat_cols = df.select_dtypes(exclude=np.number).columns
for col in cat_cols:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicate records
df = df.drop_duplicates().reset_index(drop=True)

# Calculate average score
df["Average_Score"] = df[["Assignment_Score", "Exam_Score"]].mean(axis=1)

# Classify student performance
labels = ["Needs Improvement", "Average", "Good", "Excellent"]
df["Performance"] = pd.cut(df["Average_Score"],
                           bins=[-1, 50, 70, 85, 100],
                           labels=labels)

print("\n----- CLEANED DATASET -----")
print(df.head(10))
print("\nCleaned Dataset Shape:", df.shape)

# Statistical analysis
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

# Department-wise analysis
dept_analysis = df.groupby("Department")["Exam_Score"].mean()
print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))

# Performance distribution
perf_counts = df["Performance"].value_counts().reindex(labels, fill_value=0)
print("\n----- PERFORMANCE DISTRIBUTION -----")
print(perf_counts)

# Visualization 1: Department-wise average score
plt.figure(figsize=(8, 5))
dept_analysis.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 2: Student performance distribution
plt.figure(figsize=(8, 5))
perf_counts.plot(kind="bar", color="orange", edgecolor="black")
plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

print("\nData Cleaning and EDA Completed Successfully!")
