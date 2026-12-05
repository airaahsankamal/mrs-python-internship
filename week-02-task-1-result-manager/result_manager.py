
students = [
    {"name": "Ali", "roll_number": 101, "marks": {"English": 85, "Math": 90, "Computer": 88, "Physics": 78, "Chemistry": 82}},
    {"name": "Ayesha", "roll_number": 102, "marks": {"English": 92, "Math": 95, "Computer": 90, "Physics": 89, "Chemistry": 94}},
    {"name": "Ahmed", "roll_number": 103, "marks": {"English": 65, "Math": 70, "Computer": 75, "Physics": 68, "Chemistry": 72}},
    {"name": "Sara", "roll_number": 104, "marks": {"English": 78, "Math": 82, "Computer": 85, "Physics": 80, "Chemistry": 79}},
    {"name": "Usman", "roll_number": 105, "marks": {"English": 45, "Math": 55, "Computer": 60, "Physics": 50, "Chemistry": 58}},
    {"name": "Hina", "roll_number": 106, "marks": {"English": 88, "Math": 92, "Computer": 95, "Physics": 90, "Chemistry": 87}},
    {"name": "Hamza", "roll_number": 107, "marks": {"English": 35, "Math": 45, "Computer": 55, "Physics": 38, "Chemistry": 60}},
    {"name": "Zainab", "roll_number": 108, "marks": {"English": 72, "Math": 75, "Computer": 80, "Physics": 74, "Chemistry": 78}},
    {"name": "Bilal", "roll_number": 109, "marks": {"English": 55, "Math": 62, "Computer": 58, "Physics": 65, "Chemistry": 60}},
    {"name": "Fatima", "roll_number": 110, "marks": {"English": 96, "Math": 98, "Computer": 94, "Physics": 97, "Chemistry": 95}}
]


def add_student():
    name = input("Enter student name: ")
    roll_number = int(input("Enter roll number: "))

    for student in students:
        if student["roll_number"] == roll_number:
            print("Roll number already exists!")
            return

    marks = {}
    subjects = ["English", "Math", "Computer", "Physics", "Chemistry"]

    for subject in subjects:
        mark = float(input(f"Enter marks in {subject}: "))
        marks[subject] = mark

    student = {
        "name": name,
        "roll_number": roll_number,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")


def find_student():
    roll_number = int(input("Enter roll number to search: "))

    for student in students:
        if student["roll_number"] == roll_number:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_number"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")


def update_marks():
    roll_number = int(input("Enter roll number: "))

    for student in students:
        if student["roll_number"] == roll_number:
            print("Student found:", student["name"])

            subject = input("Enter subject name: ").title()

            if subject in student["marks"]:
                new_marks = float(input("Enter new marks: "))

                if 0 <= new_marks <= 100:
                    student["marks"][subject] = new_marks
                    print("Marks updated successfully!")
                else:
                    print("Marks must be between 0 and 100!")
            else:
                print("Invalid subject!")

            return

    print("Student not found!")


def delete_student():
    roll_number = int(input("Enter roll number to delete: "))

    for student in students:
        if student["roll_number"] == roll_number:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


def calculate_result(student):
    marks = student["marks"]

    total = sum(marks.values())
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    return total, percentage, grade


def display_results():
    print("\n" + "=" * 75)
    print(f"{'Name':<15}{'Roll No':<12}{'Total':<12}{'Percentage':<15}{'Grade':<10}")
    print("=" * 75)

    for student in students:
        total, percentage, grade = calculate_result(student)

        print(
            f"{student['name']:<15}"
            f"{student['roll_number']:<12}"
            f"{total:<12}"
            f"{percentage:<15.2f}"
            f"{grade:<10}"
        )

    print("=" * 75)


def class_report():
    if not students:
        print("No student records available!")
        return

    total_percentages = []

    for student in students:
        total, percentage, grade = calculate_result(student)
        total_percentages.append(percentage)

    class_average = sum(total_percentages) / len(students)

    print("\n========== CLASS REPORT ==========")
    print(f"Class Average: {class_average:.2f}%")

    top_students = sorted(
        students,
        key=lambda student: calculate_result(student)[1],
        reverse=True
    )

    print("\nTop 3 Students:")

    for student in top_students[:3]:
        total, percentage, grade = calculate_result(student)
        print(f"{student['name']} - {percentage:.2f}% - Grade {grade}")

    subjects = ["English", "Math", "Computer", "Physics", "Chemistry"]

    print("\nHighest Marks in Each Subject:")

    for subject in subjects:
        highest = max(student["marks"][subject] for student in students)
        print(f"{subject}: {highest}")

    pass_count = 0
    fail_count = 0

    for student in students:
        if any(mark < 40 for mark in student["marks"].values()):
            fail_count += 1
        else:
            pass_count += 1

    print("\nPass Students:", pass_count)
    print("Fail Students:", fail_count)
    print("==================================")


def main():
    while True:
        print("\n===== STUDENT RESULT MANAGER =====")
        print("1. Add Student")
        print("2. Find Student")
        print("3. Update Marks")
        print("4. Delete Student")
        print("5. Display Results")
        print("6. Class Report")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            find_student()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_results()
        elif choice == "6":
            class_report()
        elif choice == "7":
            print("Thank you for using Student Result Manager!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
