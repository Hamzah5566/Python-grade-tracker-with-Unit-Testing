# Grade Management System

A desktop application that reads student results from a CSV file and calculates a weighted final
mark per module. Built with Tkinter, with the calculation covered by a unit test suite.

## What it demonstrates

- **Multithreading.** The calculation runs on a worker thread rather than the main loop, so the
  interface stays responsive while it works instead of freezing.
- **A tested calculation.** The weighting logic is separated from the interface, which is what
  makes it testable at all — 9 unit tests cover each weight, the total, and the boundaries.
- **CSV parsing** with a file picker dialog.
- **Object-oriented design**: `myStudent` owns the marks and the weighting, `GUIResults` owns the
  interface, and the parsing functions sit outside both.

## The weighting

| Component | Weight |
|---|---|
| Quiz | 10% |
| Project | 20% |
| Practical exam | 20% |
| Final exam | 50% |

The weights total 100%, which is asserted by one of the tests.

## Running it

```bash
python grade_tracker.py
```

Then choose **Load CSV File**, pick `sample_grades.csv` (included), and choose **Calculate
Grades**. Results appear after a short delay, which is the worker thread doing its work.

Your CSV needs a header row and these five columns:

```csv
Module,Quiz,Project,FinalExam,PracticalExam
Programming,85,90,78,82
```

## Running the tests

```bash
python -m unittest test_grade_tracker -v
```

```
Ran 9 tests in 0.001s

OK
```

## Built with

Python 3, Tkinter and `unittest` — all standard library, no third-party packages.
