STUDENT_RECORDS = [
    {"roll": "BSCS-101", "name": "Ali", "attended": 36, "total": 40},
    {"roll": "BSCS-102", "name": "Sara", "attended": 28, "total": 40},
    {"roll": "BSCS-103", "name": "Ahmed", "attended": 30, "total": 40},
]


def attendance_percentage(attended, total):
    if total <= 0 or attended < 0 or attended > total:
        return None
    return attended / total * 100


def generate_report(records):
    report = []
    seen_roll_numbers = set()

    # The first valid record for a roll number is kept; later duplicates are skipped.
    for student in records:
        roll_number = student.get("roll", "").strip().upper()
        name = student.get("name", "").strip()

        if roll_number == "" or name == "":
            print("Invalid student record: roll number and name are required. Skipping record.")
        else:
            try:
                attended = int(student["attended"])
                total = int(student["total"])
            except (KeyError, TypeError, ValueError):
                print("Invalid attendance data for " + roll_number + ". Skipping record.")
            else:
                percentage = attendance_percentage(attended, total)

                if percentage is None:
                    print("Invalid attendance for " + roll_number + ". Skipping record.")
                elif roll_number in seen_roll_numbers:
                    print("Duplicate roll number " + roll_number + ". Skipping later record.")
                else:
                    seen_roll_numbers.add(roll_number)

                    if percentage >= 75:
                        status = "Eligible"
                    else:
                        status = "Not eligible"

                    report.append({
                        "roll": roll_number,
                        "name": name,
                        "attended": attended,
                        "total": total,
                        "percentage": percentage,
                        "status": status,
                    })

    return report


def main():
    report = generate_report(STUDENT_RECORDS)

    print("University Exam Eligibility Report")
    for student in report:
        print(
            student["roll"] + " - " + student["name"] + ": "
            + student["status"] + " ("
            + format(student["percentage"], ".2f") + "%)"
        )

    eligible_roll_numbers = []
    for student in report:
        if student["status"] == "Eligible":
            eligible_roll_numbers.append(student["roll"])

    print("Eligible student count: " + str(len(eligible_roll_numbers)))
    if eligible_roll_numbers:
        print("Eligible roll numbers: " + ", ".join(eligible_roll_numbers))
    else:
        print("Eligible roll numbers: None")

    search_roll_number = input("Enter a roll number to search: ").strip().upper()
    student_found = False

    for student in report:
        if student["roll"] == search_roll_number:
            print(
                student["name"] + " (" + student["roll"] + "): "
                + student["status"] + " ("
                + format(student["percentage"], ".2f") + "%)"
            )
            student_found = True

    if student_found == False:
        print("Student not found.")


if __name__ == "__main__":
    main()

