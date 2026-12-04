# Ex. No. 10 - Prompt Design and Evaluation Using Generative AI
# Fixes:
#  * Removed the Colab-only upload; the input CSV (copied from the lab manual)
#    is created automatically if it is not present.
#  * Keyword checks now match whole words / phrases, so "under" no longer
#    matches inside words like "understand", and "report" inside "reporter".
import os
import re

import pandas as pd

FILENAME = "experiment_10_prompt_evaluation.csv"

SAMPLE_ROWS = [
    ("P101", "Explain photosynthesis", "Explain photosynthesis.",
     "Act as a biology tutor. Explain photosynthesis for a Grade 8 student in "
     "120 words. Include sunlight, chlorophyll, carbon dioxide and water. "
     "Give one example."),
    ("P102", "Write a formal email", "Write an email.",
     "Act as a communication assistant. Draft a polite email to a project "
     "manager requesting a two-day report extension. Include a subject and "
     "keep the body under 120 words."),
    ("P103", "Python debugging", "Fix my code.",
     "Act as a Python mentor. Review the supplied function, identify the "
     "IndexError, provide corrected code and explain the fix in three bullet "
     "points."),
    ("P104", "Summarize a report", "Summarize this.",
     "Act as a research assistant. Summarize the supplied report for a college "
     "student in five bullet points. Preserve key facts and do not add "
     "unsupported information."),
    ("P105", "Compare algorithms", "Which is better?",
     "Act as an algorithms instructor. Compare merge sort and bubble sort in a "
     "table using time complexity, space complexity, stability and use cases."),
]
COLUMNS = ["Prompt_ID", "Task", "Weak_Prompt", "Improved_Prompt"]

if not os.path.exists(FILENAME):
    pd.DataFrame(SAMPLE_ROWS, columns=COLUMNS).to_csv(FILENAME, index=False)
    print(f"(Created sample input file: {FILENAME})\n")

df = pd.read_csv(FILENAME)

CRITERIA = {
    "Role": ["act as", "you are"],
    "Context": ["student", "manager", "college", "project", "report"],
    "Clear task": ["explain", "draft", "review", "summarize", "compare"],
    "Constraints": ["words", "bullet", "under", "three", "five"],
    "Output format": ["table", "subject", "bullet points", "example"],
}


def has_any(text, phrases):
    return any(re.search(r"\b" + re.escape(p) + r"\b", text) for p in phrases)


def evaluate_prompt(prompt):
    text = str(prompt).lower()
    features = {name: has_any(text, words) for name, words in CRITERIA.items()}
    return sum(features.values()), features


print("----- PROMPT DESIGN AND EVALUATION -----")
for _, row in df.iterrows():
    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])
    improved_score, features = evaluate_prompt(row["Improved_Prompt"])

    print(f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}")
    print(f"Weak prompt score     : {weak_score}/5")
    print(f"Improved prompt score : {improved_score}/5")
    print("Satisfied features    :",
          ", ".join(k for k, v in features.items() if v) or "None")
    print("Evaluation            :",
          "Improved" if improved_score > weak_score else "Needs review")

df["Weak_Score"] = df["Weak_Prompt"].apply(lambda x: evaluate_prompt(x)[0])
df["Improved_Score"] = df["Improved_Prompt"].apply(lambda x: evaluate_prompt(x)[0])

print("\n----- OVERALL SUMMARY -----")
print("Average weak prompt score    :", round(df["Weak_Score"].mean(), 2))
print("Average improved prompt score:", round(df["Improved_Score"].mean(), 2))

print("\nEvaluation completed. This is a rule-based prompt-quality checklist, "
      "not an LLM evaluation.")
