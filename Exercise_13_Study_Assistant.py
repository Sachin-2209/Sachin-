# Ex. No. 13 - AI-Powered Study Assistant Using Python and Generative AI
# Fixes:
#  * Removed the Colab-only upload; the input CSV (copied from the lab manual)
#    is created automatically if it is not present.
#  * Empty CSV cells no longer break the text join (str() around each field).
#  * The assistant now loops so several topics can be studied; type 'exit' to stop.
import os
import re

import pandas as pd

FILENAME = "experiment_13_study_materials.csv"

SAMPLE_ROWS = [
    ("S101", "Python", "Functions",
     "A function is a reusable block of code that performs a specific task. "
     "It can accept parameters and return a value.",
     "function parameter return reusable",
     "What keyword defines a function in Python?", "def", "Easy"),
    ("S102", "Python", "Lists",
     "A list is an ordered and mutable collection that can store multiple items. "
     "List indexing starts at zero.",
     "list mutable ordered index",
     "Are Python lists mutable or immutable?", "Mutable", "Easy"),
    ("S103", "Artificial Intelligence", "Machine Learning",
     "Machine learning is a branch of AI in which systems learn patterns from "
     "data to make predictions or decisions.",
     "machine learning data patterns prediction",
     "What do machine learning systems learn from?", "Data", "Easy"),
    ("S104", "Artificial Intelligence", "Neural Networks",
     "A neural network is a computational model inspired by connected neurons. "
     "It contains layers of nodes that learn patterns through training.",
     "neural network layers nodes training",
     "What are the basic units in a neural network commonly called?",
     "Nodes or neurons", "Medium"),
    ("S105", "Data Science", "Data Cleaning",
     "Data cleaning identifies and corrects missing, duplicate, inconsistent or "
     "inaccurate data before analysis.",
     "data cleaning missing duplicate inconsistent",
     "Name two problems addressed during data cleaning.",
     "Missing values and duplicate records", "Easy"),
    ("S106", "Data Science", "Data Visualization",
     "Data visualization presents information graphically using charts and plots "
     "to reveal patterns, trends and comparisons.",
     "visualization charts patterns trends",
     "Which chart is useful for showing change over time?", "Line chart", "Easy"),
]
COLUMNS = ["Material_ID", "Topic", "Concept", "Explanation", "Keywords",
           "Quiz_Question", "Answer", "Difficulty"]

if not os.path.exists(FILENAME):
    pd.DataFrame(SAMPLE_ROWS, columns=COLUMNS).to_csv(FILENAME, index=False)
    print(f"(Created sample input file: {FILENAME})\n")

df = pd.read_csv(FILENAME).fillna("")


def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))


def retrieve_material(query):
    query_words = tokenize(query)
    if not query_words:
        return None, 0

    scores = []
    for _, row in df.iterrows():
        searchable_text = " ".join(str(row[c]) for c in
                                   ["Topic", "Concept", "Explanation", "Keywords"])
        material_words = tokenize(searchable_text)
        score = len(query_words & material_words) / len(query_words)
        scores.append(score)

    best_index = scores.index(max(scores))
    if scores[best_index] == 0:
        return None, 0
    return df.iloc[best_index], scores[best_index]


def study_assistant(query):
    material, score = retrieve_material(query)
    if material is None:
        print("No matching material found. Try another concept.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic       :", material["Topic"])
    print("Concept     :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")

    print("\n----- QUICK QUIZ -----")
    print("Question    :", material["Quiz_Question"])
    print("Difficulty  :", material["Difficulty"])
    print("Answer      :", material["Answer"])


print("Available concepts:", ", ".join(df["Concept"].tolist()))

while True:
    query = input("\nEnter a topic or concept to study (or 'exit' to quit): ").strip()
    if query.lower() in ("exit", "quit", "q", ""):
        break
    study_assistant(query)

print("\nStudy assistant session completed.")
print("Note: Matching is based on CSV keyword overlap, not a live Generative AI model.")
