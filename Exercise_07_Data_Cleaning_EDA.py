# Ex. No. 7 - Data Cleaning and Exploratory Data Analysis Using Pandas
# Fixes:
#  * The manual's "%%writefile students1.csv" is a Colab-only magic command and
#    is a syntax error in a .py file. Part B now writes the CSV with plain Python.
#  * Missing categorical values are filled with the mode (step 5 of the algorithm).
#  * Duplicates are removed BEFORE filling, so filled means are not skewed.
import pandas as pd


def clean_and_analyse(df):
    print("--- Original Dataset ---")
    print(df)

    print("\nMissing Values:")
    print(df.isnull().sum())

    # Remove duplicate records
    df = df.drop_duplicates().copy()

    # Missing value treatment: numeric -> mean, categorical -> mode
    for col in ["Attendance", "Mark"]:
        df[col] = df[col].fillna(df[col].mean())
    for col in ["Name", "Department"]:
        if df[col].isnull().any():
            df[col] = df[col].fillna(df[col].mode()[0])

    print("\n--- Cleaned Dataset ---")
    print(df)

    print("\n--- Descriptive Statistics ---")
    print(df.describe())

    print("\n--- Department-wise Average Marks ---")
    print(df.groupby("Department")["Mark"].mean().round(2))

    print("\n--- EDA Summary ---")
    print("Highest Mark       :", df["Mark"].max())
    print("Lowest Mark        :", df["Mark"].min())
    print("Average Mark       :", round(df["Mark"].mean(), 2))
    print("Average Attendance :", round(df["Attendance"].mean(), 2))


# ---------------- Part A: dataset created in code ----------------
print("=========== PART A: In-memory dataset ===========")
data = {
    "Name": ["Anitha", "Bala", "Chitra", "Dinesh", "Ezhil", "Fathima"],
    "Department": ["CSE", "CSE", "ECE", "CSE", "ECE", "CSE"],
    "Attendance": [92, 85, None, 88, 95, 90],
    "Mark": [86, 91, 78, None, 95, 82]
}
clean_and_analyse(pd.DataFrame(data))

# ---------------- Part B: dataset loaded from a CSV file ----------------
print("\n\n=========== PART B: CSV dataset ===========")
csv_text = """Name,Department,Attendance,Mark
Asha,CSE,90,88
Bala,CSE,80,76
Charan,ECE,,92
Divya,ECE,95,
Eshan,CSE,85,84
"""
filename = "students1.csv"
with open(filename, "w", encoding="utf-8") as f:
    f.write(csv_text)

clean_and_analyse(pd.read_csv(filename))
