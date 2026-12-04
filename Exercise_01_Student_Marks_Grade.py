# Ex. No. 1 - Student Marks, Percentage, Grade and Academic Performance
# Fixes: input validation (marks 0-100, at least one subject) so the program
# no longer crashes on bad input or divides by zero.


def read_int(prompt, minimum=1):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                print(f"Please enter a number >= {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_mark(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Mark must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


name = input("Enter student name: ")
n = read_int("Enter number of subjects: ")

total = 0
for i in range(1, n + 1):
    mark = read_mark(f"Enter mark for Subject {i}: ")
    total += mark

percentage = total / n   # each subject is out of 100

if percentage >= 90:
    grade = "A+"
    performance = "Outstanding"
elif percentage >= 80:
    grade = "A"
    performance = "Excellent"
elif percentage >= 70:
    grade = "B"
    performance = "Very Good"
elif percentage >= 60:
    grade = "C"
    performance = "Good"
elif percentage >= 50:
    grade = "D"
    performance = "Average"
else:
    grade = "F"
    performance = "Needs Improvement"

print("\n--- Academic Performance ---")
print("Student Name :", name)
print("Total Marks  :", total)
print("Percentage   :", round(percentage, 2), "%")
print("Grade        :", grade)
print("Performance  :", performance)
