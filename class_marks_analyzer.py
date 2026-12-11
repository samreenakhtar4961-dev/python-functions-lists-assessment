"""Analyze class marks using lists, loops, and built-in functions."""


# Gets a valid positive number of students for the class.
def get_student_count():
    """Get a positive whole number of students."""
    while True:
        try:
            count = int(input("Enter number of students in the class: "))
            if count > 0:
                return count
            print("Enter at least one student.")
        except ValueError:
            print("Please enter a whole number.")


# Gets a non-empty student name and formats it consistently.
def get_student_name():
    """Get a non-empty student name and format it consistently."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name.title()
        print("Name cannot be empty.")


# Gets and validates one student's mark from 0 to 100.
def get_valid_mark():
    """Get a mark between 0 and 100."""
    while True:
        try:
            mark = float(input("Enter marks (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


# Finds all students whose marks match a given value.
def names_with_mark(names, marks, target):
    """Return every student who achieved the target mark."""
    return [names[i] for i in range(len(marks)) if marks[i] == target]


# Calculates class statistics and prints the analysis report.
def display_report(names, marks):
    """Calculate class statistics and display the class report."""
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    high_names = names_with_mark(names, marks, highest)
    low_names = names_with_mark(names, marks, lowest)
    passed = sum(1 for mark in marks if mark >= 50)
    failed = len(marks) - passed
    above_average = [
        f"{names[i]} ({marks[i]:.2f})"
        for i in range(len(marks)) if marks[i] > average
    ]
    descending_marks = sorted(marks, reverse=True)

    print("\n" + "=" * 58)
    print("                    CLASS MARKS REPORT")
    print("=" * 58)
    print(f"Number of students : {len(names)}")
    print(f"Class average      : {average:.2f}")
    print(f"Highest marks      : {highest:.2f}")
    print(f"Scored by          : {', '.join(high_names)}")
    print(f"Lowest marks       : {lowest:.2f}")
    print(f"Scored by          : {', '.join(low_names)}")
    print(f"Students passed    : {passed}")
    print(f"Students failed    : {failed}")
    print("\nStudents above the class average:")
    if above_average:
        for student in above_average:
            print(f"- {student}")
    else:
        print("- None")
    print("\nMarks sorted from highest to lowest:")
    print(", ".join(f"{mark:g}" for mark in descending_marks))
    print("=" * 58)


# Collects class data and calls the report function.
def main():
    """Collect student names and marks, then display the class analysis."""
    print("=" * 58)
    print("                    CLASS MARKS ANALYZER")
    print("=" * 58)
    count = get_student_count()
    names = []
    marks = []

    for number in range(1, count + 1):
        print(f"\nStudent {number} of {count}")
        names.append(get_student_name())
        marks.append(get_valid_mark())

    display_report(names, marks)


if __name__ == "__main__":
    main()
