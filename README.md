# Week 7 Assignment: My Notes & The Report Builder

This project practices safe file handling, appending and reading text files, reading CSV data, and handling a missing file.

## Files

- `my_notes.py` — writes three notes, appends a fourth note, prints the notes, and counts the lines.
- `my_notes.txt` — the four notes created by `my_notes.py`.
- `report_builder.py` — reads learner scores from the CSV, counts passes and failures, calculates the average, and writes a report.
- `hubs.csv` — the learner names, hub names, and scores used by the report builder.
- `report.txt` — the generated learner report.
- `README.md` — explains the project files and how to run the programs.

## What happens if `"a"` is changed to `"w"` in Question 1?

The `"w"` mode overwrites the file instead of adding to the end. The fourth note would erase the first three notes, leaving only `I added this later` in the file.

## How to run

Open this folder in VS Code. In the terminal, run:

```bash
python my_notes.py
python report_builder.py
```

Run both commands from this project folder so Python can find `hubs.csv`.

## Expected results

`my_notes.py` prints four notes and `Total lines: 4`.

`report_builder.py` creates `report.txt` containing:

```text
LEARNER REPORT
Total learners: 5
Passed: 3
Failed: 2
Average score: 63.2
```

## Test the missing-file handling

1. Rename `hubs.csv` to `hubs_backup.csv`.
2. Run `python report_builder.py`.
3. The program prints `hubs.csv not found` and does not crash.
4. Rename `hubs_backup.csv` back to `hubs.csv`.
