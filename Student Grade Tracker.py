def show_menu():
    print("\n===== STUDENT GRADE TRACKER =====")
    print("1. Add Student Grade")
    print("2. View All Grades")
    print("3. Calculate Average Grade")
    print("4. Exit")

def add_grade(grades):
    name = input("Enter student name: ")
    try:
        grade = float(input(f"Enter grade for {name}: "))
    except ValueError:
        print("Invalid grade! Must be a number.")
        return
    grades[name] = grade
    print(f"Grade for {name} added successfully.")

def view_grades(grades):
    if not grades:
        print("\nNo student grades recorded yet.")
    else:
        print("\n--- STUDENT GRADES ---")
        for student, grade in grades.items():
            print(f"{student}: {grade}")

def calculate_average(grades):
    if not grades:
        print("\nNo grades available to calculate average.")
    else:
        average = sum(grades.values()) / len(grades)
        print(f"\nClass Average Grade: {average:.2f}")

def main():
    grades = {}  # Dictionary to store student names and grades
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            add_grade(grades)
        elif choice == '2':
            view_grades(grades)
        elif choice == '3':
            calculate_average(grades)
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select from 1-4.")

if __name__ == "__main__":
    main()

