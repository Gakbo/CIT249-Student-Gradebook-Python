class StudentGradebook:
    def __init__(self):
        """Initializes an empty gradebook."""
        self.gradebook = {}  # Dictionary to store student grades.

    def add_student(self, student_name):
        """Adds a new student to the gradebook."""
        if student_name not in self.gradebook:
            self.gradebook[student_name] = {}
            print(f"Student '{student_name}' has been added.")
        else:
            print(f"Student '{student_name}' already exists.")

    def add_grade(self, student_name, assignment_name, grade):
        """Adds or updates a grade for a student on a specific assignment."""
        if student_name in self.gradebook:
            self.gradebook[student_name][assignment_name] = grade
            print(f"Grade for '{assignment_name}' added/updated for '{student_name}'.")
        else:
            print(f"Student '{student_name}' does not exist. Add the student first.")

    def calculate_average(self, student_name):
        """Calculates the average grade for a student."""
        if student_name in self.gradebook:
            grades = self.gradebook[student_name].values()
            if grades:
                average = sum(grades) / len(grades)
                return average
            else:
                print(f"No grades available for '{student_name}'.")
                return None
        else:
            print(f"Student '{student_name}' does not exist.")
            return None

    def generate_report_card(self, student_name):
        """Generates a report card showing all grades and the average grade for a student."""
        if student_name in self.gradebook:
            print(f"\nReport Card for {student_name}:")
            for assignment, grade in self.gradebook[student_name].items():
                print(f"  {assignment}: {grade}")
            average = self.calculate_average(student_name)
            if average is not None:
                print(f"  Average Grade: {average:.2f}\n")
        else:
            print(f"Student '{student_name}' does not exist.")

    def highest_grade(self):
        """Finds the highest grade across all students and assignments."""
        highest = None
        highest_student = None
        highest_assignment = None

        for student, assignments in self.gradebook.items():
            for assignment, grade in assignments.items():
                if highest is None or grade > highest:
                    highest = grade
                    highest_student = student
                    highest_assignment = assignment

        if highest is not None:
            print(f"\nHighest Grade:")
            print(f"  {highest_student} scored {highest} on '{highest_assignment}'.\n")
        else:
            print("No grades available in the gradebook.")

def main():
    gradebook = StudentGradebook()

    while True:
        print("\nStudent Gradebook Menu:")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. Calculate Average")
        print("4. Generate Report Card")
        print("5. Find Highest Grade")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == '1':
                student_name = input("Enter student name: ")
                gradebook.add_student(student_name)
            elif choice == '2':
                student_name = input("Enter student name: ")
                assignment_name = input("Enter assignment name: ")
                while True:
                    try:
                        grade = float(input("Enter grade (0-100): "))
                        if 0 <= grade <= 100:
                            gradebook.add_grade(student_name, assignment_name, grade)
                            break
                        else:
                            print("Invalid grade. Please enter a number between 0 and 100.")
                    except ValueError:
                        print("Invalid input. Please enter a numerical grade.")

            elif choice == '3':
                student_name = input("Enter student name: ")
                average = gradebook.calculate_average(student_name)
                if average is not None:
                    print(f"{student_name}'s average grade: {average:.2f}")
            elif choice == '4':
                student_name = input("Enter student name: ")
                gradebook.generate_report_card(student_name)
            elif choice == '5':
                gradebook.highest_grade()
            elif choice == '6':
                print("Exiting Gradebook.")
                break
            else:
                print("Invalid choice. Please try again.")
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
