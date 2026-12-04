# Ex. No. 11 - Role-Based, Zero-Shot, One-Shot and Few-Shot Prompting
# Fixes:
#  * Removed the Colab-only upload; the input CSV (copied from the lab manual)
#    is created automatically if it is not present.
#  * Few-Shot prompts used hard-coded SENTIMENT examples even for the ticket
#    PRIORITY task (T105). Few-shot prompts now use the example from the CSV
#    plus a second example that matches the task.
#  * Empty CSV cells (NaN) are handled safely.
#  * Grammar: "a Academic" -> "an Academic" (correct article chosen).
#  * Punctuation is stripped properly before sentiment matching.
import os
import string

import pandas as pd

FILENAME = "experiment_11_prompting_techniques.csv"

SAMPLE_ROWS = [
    ("T101", "Zero-Shot", "Sentiment analyst", "Classify review sentiment",
     "The delivery was quick and the product works perfectly.", "", ""),
    ("T102", "One-Shot", "Customer feedback analyst", "Classify review sentiment",
     "The battery stopped working after one day.",
     "The service was excellent and helpful.", "Positive"),
    ("T103", "Few-Shot", "Product review analyst", "Classify review sentiment",
     "The camera quality is poor and the screen is dull.",
     "The package arrived early and I love the quality.", "Positive"),
    ("T104", "Role-Based", "Academic writing tutor",
     "Rewrite the sentence professionally",
     "hey, send me the project file now", "", ""),
    ("T105", "Few-Shot", "Support analyst", "Classify ticket priority",
     "The application is unavailable for every user.",
     "Login is slow for one user.", "Low"),
]
COLUMNS = ["Example_ID", "Technique", "Role", "Task", "Input_Text",
           "Example_Input", "Example_Output"]

if not os.path.exists(FILENAME):
    pd.DataFrame(SAMPLE_ROWS, columns=COLUMNS).to_csv(FILENAME, index=False)
    print(f"(Created sample input file: {FILENAME})\n")

df = pd.read_csv(FILENAME).fillna("")

positive_words = {"quick", "perfectly", "excellent", "helpful", "love", "early", "great"}
negative_words = {"poor", "dull", "stopped", "broken", "slow", "unavailable"}

# Extra examples used to complete few-shot prompts, chosen by task type
EXTRA_EXAMPLES = {
    "sentiment": ("Poor quality and broken parts.", "Negative"),
    "priority": ("The payment page is down for all customers.", "High"),
}


def article(word):
    return "an" if word[:1].lower() in "aeiou" else "a"


def sentiment_demo(sentence):
    cleaned = sentence.lower().translate(str.maketrans("", "", string.punctuation))
    words = set(cleaned.split())
    score = len(words & positive_words) - len(words & negative_words)
    return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"


def priority_demo(sentence):
    text = sentence.lower()
    high_signals = ["unavailable", "every user", "all users", "down", "crash"]
    return "High" if any(s in text for s in high_signals) else "Low"


def task_type(task):
    task = task.lower()
    if "sentiment" in task:
        return "sentiment"
    if "priority" in task:
        return "priority"
    return "rewrite"


def construct_prompt(row):
    role = row["Role"]
    task = row["Task"]
    text = row["Input_Text"]
    technique = row["Technique"]
    intro = f"You are {article(role)} {role}."

    if technique == "Zero-Shot":
        return f"{intro} {task}: {text}"

    if technique == "One-Shot":
        return (f"{intro} {task}. Example: "
                f"{row['Example_Input']} -> {row['Example_Output']}. "
                f"New input: {text}")

    if technique == "Few-Shot":
        examples = []
        if row["Example_Input"]:
            examples.append(f"{row['Example_Input']} -> {row['Example_Output']}")
        extra = EXTRA_EXAMPLES.get(task_type(task))
        if extra:
            examples.append(f"{extra[0]} -> {extra[1]}")
        return f"{intro} {task}. Examples: {'; '.join(examples)}. New input: {text}"

    # Role-Based
    return f"Act as {article(role)} {role}. {task}: {text}"


print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")
for _, row in df.iterrows():
    prompt = construct_prompt(row)
    kind = task_type(row["Task"])

    if kind == "sentiment":
        response = sentiment_demo(row["Input_Text"])
    elif kind == "priority":
        response = priority_demo(row["Input_Text"])
    else:
        response = ("Suggested rewrite: Please share the project file "
                    "at your earliest convenience.")

    print(f"\nID: {row['Example_ID']} | Technique: {row['Technique']}")
    print("Constructed prompt:", prompt)
    print("Python demonstration response:", response)

print("\nDemonstration completed. Responses use predefined Python rules, "
      "not a live LLM.")
