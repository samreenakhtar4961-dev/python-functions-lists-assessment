# Python Functions, Strings and Lists Assessment

## 1. Project Title and Overview

This project contains two separate Python programs. The first creates a result card for one student using functions and strings. The second analyzes marks for a whole class using lists and list operations.

## 2. Description of Both Programs

### Task 1 — Student Result Card Generator
The program asks for a student's name, digits-only roll number, and marks in five subjects: English, Mathematics, Science, Computer, and Urdu. It validates each mark from 0 to 100, formats the name with `.strip()` and `.title()`, calculates the total and percentage, assigns the required grade, and prints a neat result card. If any subject mark is below 40, the final grade and result are Fail regardless of the percentage.

Required functions included:
- `get_valid_marks(subject)`
- `calculate_percentage(total, max_total)`
- `get_grade(percentage)`
- `format_name(name)`

### Task 2 — Class Marks Analyzer
The program asks for the number of students and stores names and marks in separate lists using `append()`. It validates marks, calculates the class average, highest and lowest marks, identifies all students with those marks, counts pass (50 or more) and fail results, lists students above average, and sorts marks from highest to lowest.

## 3. Python Concepts Used
- Functions (`def`, parameters, `return`)
- Strings and `.strip()`, `.title()`, `.isdigit()`
- Lists and `append()`
- `for` and `while` loops, `range()`
- `len()`, `sum()`, `max()`, `min()`, `sorted()`
- `if`, `elif`, `else`
- Variables, input, output, arithmetic and f-strings
- Input validation and `try`/`except`
- List comprehensions

## 4. Project Structure

```text
python-functions-lists-assessment/
├── result_card_generator.py
├── class_marks_analyzer.py
└── README.md
```

## 5. How to Run Both Programs

Install Python 3, open a terminal in the project folder, and run:

```bash
python result_card_generator.py
python class_marks_analyzer.py
```

Use `python3` instead of `python` if required by your computer.

## 6. Sample Input and Output

### Task 1 — Result Card

Sample input:
```text
Student name:   aYESHA kHAN
Roll number: 1025
English: 95
Mathematics: 88
Science: 92
Computer: 90
Urdu: 85
```

Sample output:
```text
Student Name       : Ayesha Khan
Roll Number        : 1025
English                    95.00            100
Mathematics                88.00            100
Science                    92.00            100
Computer                   90.00            100
Urdu                       85.00            100
Total Marks               450.00            500
Percentage         : 90.00%
Grade              : A+
Result             : Pass
```

A student scoring `95, 95, 95, 95, 35` receives Fail even though the overall percentage is 83.00%, because one subject is below 40.

### Task 2 — Class Marks Analyzer

Sample input:
```text
Number of students: 4
Ali, 80
Sara, 90
Ahmed, 40
Hina, 70
```

Sample output:
```text
Number of students : 4
Class average      : 70.00
Highest marks      : 90.00
Scored by          : Sara
Lowest marks       : 40.00
Scored by          : Ahmed
Students passed    : 3
Students failed    : 1

Students above the class average:
- Ali (80.00)
- Sara (90.00)

Marks sorted from highest to lowest:
90, 80, 70, 40
```

## 7. Unit Cases, Test Cases, and Test Results

The following are test scenarios and expected results. Run them in Python and record the observed result before submission.

### Task 1 — Result Card Generator

| ID | Test scenario | Expected result | Test result |
|---|---|---|---|
| R1 | Marks 95, 90, 92, 90, 85 | 90.40%, A+, Pass | Pending local execution |
| R2 | Marks 85, 80, 82, 84, 80 | 82.20%, A, Pass | Pending local execution |
| R3 | Marks 75, 70, 72, 74, 70 | 72.20%, B, Pass | Pending local execution |
| R4 | Marks 65, 60, 62, 64, 60 | 62.20%, C, Pass | Pending local execution |
| R5 | Marks 55, 50, 52, 54, 50 | 52.20%, D, Pass | Pending local execution |
| R6 | Marks 95, 95, 95, 95, 35 | Fail due to a subject below 40 | Pending local execution |
| R7 | All five marks are 45 | Grade Fail and result Fail | Pending local execution |
| R8 | Enter -1 or 101 for a subject mark | Reject and ask again | Pending local execution |
| R9 | Enter text for a subject mark | Reject and ask again | Pending local execution |
| R10 | Enter roll number `12A5` | Reject; accept digits-only roll | Pending local execution |
| R11 | Name contains extra spaces and mixed case | Trim spaces and title-case name | Pending local execution |

### Task 2 — Class Marks Analyzer

| ID | Test scenario | Expected result | Test result |
|---|---|---|---|
| C1 | Marks 80, 90, 40, 70 | Average 70; highest 90; lowest 40; 3 pass, 1 fail | Pending local execution |
| C2 | Marks 50, 50, 50 | Average 50; all pass; nobody above average | Pending local execution |
| C3 | Marks 0 and 100 | Average 50; one pass and one fail | Pending local execution |
| C4 | Two students both score 90 | Both names listed as highest scorers | Pending local execution |
| C5 | Enter -5 or 101 for a mark | Reject and ask again | Pending local execution |
| C6 | Enter text instead of a mark | Reject and ask again | Pending local execution |
| C7 | Enter 0 or a negative student count | Reject and ask again | Pending local execution |
| C8 | One student scores 75 | Average, highest, and lowest are 75 | Pending local execution |

**Test results:** The table gives the expected behavior and a result field. Run each scenario in Python, then change the result field to PASS only after confirming the actual output.

## 8. Author Details

Replace these placeholders before submission:
- **GitHub Username:** `samreenakhtar4961-dev`
- **Email:** `samreenakhtar4961@gmail.com`

## Submission Checklist
- [ ] Create repository `python-functions-lists-assessment`.
- [ ] Add `result_card_generator.py`.
- [ ] Add `class_marks_analyzer.py`.
- [ ] Add `README.md`.
- [ ] Replace author placeholders.
- [ ] Run both programs and verify the test cases.
- [ ] Submit the GitHub repository URL and all three files on LMS.
