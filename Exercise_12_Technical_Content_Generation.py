# Ex. No. 12 - AI-Assisted Generation of Technical Content and Python Programs
# Fixes:
#  * Removed the Colab-only upload; the input CSV (copied from the lab manual)
#    is created automatically if it is not present.
#  * An unknown Topic in the CSV no longer crashes with KeyError - it is skipped
#    with a message.
#  * Temperature template rejects True/False (bool is a subclass of int).
#  * Each generated .py file is compiled to confirm it is valid Python.
import os
from pathlib import Path

import pandas as pd

FILENAME = "experiment_12_technical_generation.csv"

SAMPLE_ROWS = [
    ("G101", "CSV Data Analysis",
     "Create a Python function to calculate the average of numeric values in a CSV column.",
     "Beginner Python student",
     "Validate the column, ignore missing values and round the average to two decimals."),
    ("G102", "Temperature Conversion",
     "Generate a function to convert Celsius to Fahrenheit.",
     "Beginner Python student",
     "Accept numeric input and use F = (C x 9/5) + 32."),
    ("G103", "Password Validation",
     "Generate a password-strength checker.",
     "Intermediate Python student",
     "Check length, uppercase, lowercase, digit and special character."),
    ("G104", "List Statistics",
     "Generate a function to find minimum, maximum and range.",
     "Beginner Python student",
     "Reject an empty list and return the three statistics."),
    ("G105", "Text Analysis",
     "Generate a function to count total and unique words.",
     "Beginner Python student",
     "Normalize case and remove punctuation before counting."),
]
COLUMNS = ["Task_ID", "Topic", "Task_Description", "Audience", "Requirements"]

if not os.path.exists(FILENAME):
    pd.DataFrame(SAMPLE_ROWS, columns=COLUMNS).to_csv(FILENAME, index=False)
    print(f"(Created sample input file: {FILENAME})\n")

df = pd.read_csv(FILENAME)

templates = {
    "CSV Data Analysis": '''import pandas as pd


def column_average(filename, column):
    data = pd.read_csv(filename)
    if column not in data.columns:
        raise ValueError("Column not found")
    values = pd.to_numeric(data[column], errors="coerce").dropna()
    if values.empty:
        raise ValueError("No numeric values available")
    return round(values.mean(), 2)
''',
    "Temperature Conversion": '''def celsius_to_fahrenheit(celsius):
    if isinstance(celsius, bool) or not isinstance(celsius, (int, float)):
        raise TypeError("Temperature must be numeric")
    return round((celsius * 9 / 5) + 32, 2)
''',
    "Password Validation": '''def check_password(password):
    checks = {
        "Minimum 8 characters": len(password) >= 8,
        "Uppercase": any(c.isupper() for c in password),
        "Lowercase": any(c.islower() for c in password),
        "Digit": any(c.isdigit() for c in password),
        "Special character": any(not c.isalnum() for c in password)
    }
    for rule, passed in checks.items():
        print(rule, ":", "Pass" if passed else "Fail")
    return all(checks.values())
''',
    "List Statistics": '''def list_statistics(values):
    if not values:
        raise ValueError("List cannot be empty")
    return {"minimum": min(values), "maximum": max(values),
            "range": max(values) - min(values)}
''',
    "Text Analysis": '''import string


def analyze_text(text):
    cleaned = text.translate(str.maketrans("", "", string.punctuation)).lower()
    words = cleaned.split()
    return {"total_words": len(words), "unique_words": len(set(words))}
'''
}

output_dir = Path("generated_technical_content")
output_dir.mkdir(exist_ok=True)

print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")
generated = 0
for _, row in df.iterrows():
    topic = str(row["Topic"]).strip()
    code = templates.get(topic)
    if code is None:
        print(f"\nTask ID: {row['Task_ID']} | Topic: {topic} -> no template, skipped")
        continue

    compile(code, f"{topic}.py", "exec")   # make sure the template is valid Python

    explanation = (
        f"Topic: {topic}\nAudience: {row['Audience']}\n"
        f"Task: {row['Task_Description']}\n"
        f"Requirements: {row['Requirements']}\n"
        "Approach: validate inputs, process data and present a clear result."
    )
    file_stem = str(row["Task_ID"]).lower()
    (output_dir / f"{file_stem}.py").write_text(code, encoding="utf-8")
    (output_dir / f"{file_stem}_notes.txt").write_text(explanation, encoding="utf-8")
    generated += 2

    print(f"\nTask ID: {row['Task_ID']} | Topic: {topic}")
    print(explanation)
    print("Saved:", f"{file_stem}.py", "and", f"{file_stem}_notes.txt")

print("\nTotal generated files:", generated)
print("Template-based generation completed. No external LLM is called.")
