"""Create a student's result card using functions and string methods."""

SUBJECTS = ["English", "Mathematics", "Science", "Computer", "Urdu"]


# Formats a student's name by trimming spaces and applying title case.
def format_name(name):
    """Trim extra spaces and convert the name to title case."""
    return name.strip().title()


# Repeatedly asks for a subject mark until a valid percentage is entered.
def get_valid_marks(subject):
    """Get a subject mark between 0 and 100."""
    while True:
        try:
            marks = float(input(f"Enter marks in {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


# Calculates the percentage from obtained marks and maximum marks.
def calculate_percentage(total, max_total):
    """Calculate the percentage from the total and maximum marks."""
    return (total / max_total) * 100 if max_total > 0 else 0.0


# Selects the grade that matches the student's percentage.
def get_grade(percentage):
    """Return the grade for the given percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


# Ensures a required text field is not left empty.
def get_non_empty_text(prompt):
    """Keep asking until non-empty text is provided."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


# Validates that the roll number contains digits only.
def get_roll_number():
    """Accept a roll number containing digits only."""
    while True:
        roll = input("Enter roll number (digits only): ").strip()
        if roll.isdigit():
            return roll
        print("Invalid roll number. Use digits only.")


# Runs the student result-card workflow from input to final report.
def main():
    """Collect student data, calculate the result, and print a result card."""
    print("=" * 56)
    print("                 STUDENT RESULT CARD")
    print("=" * 56)
    name = format_name(get_non_empty_text("Enter student name: "))
    roll = get_roll_number()

    marks_by_subject = {}
    for subject in SUBJECTS:
        marks_by_subject[subject] = get_valid_marks(subject)

    total = sum(marks_by_subject.values())
    max_total = len(SUBJECTS) * 100
    percentage = calculate_percentage(total, max_total)
    below_40 = [subject for subject, mark in marks_by_subject.items() if mark < 40]

    if below_40:
        grade = "Fail"
        result = "Fail"
    else:
        grade = get_grade(percentage)
        result = "Pass" if grade != "Fail" else "Fail"

    print("\n" + "=" * 56)
    print("                 STUDENT RESULT CARD")
    print("=" * 56)
    print(f"Student Name       : {name}")
    print(f"Roll Number        : {roll}")
    print("-" * 56)
    print(f"{'Subject':<25}{'Marks':>12}{'Maximum':>15}")
    print("-" * 56)
    for subject, mark in marks_by_subject.items():
        print(f"{subject:<25}{mark:>12.2f}{100:>15}")
    print("-" * 56)
    print(f"{'Total Marks':<25}{total:>12.2f}{max_total:>15}")
    print(f"Percentage         : {percentage:.2f}%")
    print(f"Grade              : {grade}")
    print(f"Result             : {result}")
    if below_40:
        print("Reason             : Below 40 in " + ", ".join(below_40))
    print("=" * 56)


if __name__ == "__main__":
    main()
