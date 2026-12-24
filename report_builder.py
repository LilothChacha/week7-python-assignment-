# Week 7 - Question 2: The Report Builder

import csv

try:
    with open("hubs.csv", "r", newline="") as f:
        rows = list(csv.DictReader(f))
except FileNotFoundError:
    # Handle a missing CSV file without crashing.
    print("hubs.csv not found")
    rows = []

total = 0
passed = 0

for row in rows:
    # Convert the CSV score from text to a whole number.
    score = int(row["score"])
    total += score
    if score >= 50:
        # Count learners who passed.
        passed += 1

# Avoid dividing by zero if hubs.csv is missing or empty.
average = round(total / len(rows), 1) if rows else 0.0
failed = len(rows) - passed

with open("report.txt", "w") as f:
    f.write("LEARNER REPORT\n")
    f.write("Total learners: " + str(len(rows)) + "\n")
    f.write("Passed: " + str(passed) + "\n")
    # Write the failed count the same way.
    f.write("Failed: " + str(failed) + "\n")
    f.write("Average score: " + str(average) + "\n")

print("Report written to report.txt")
