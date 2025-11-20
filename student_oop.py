"""
Hands-On Assignment: Object-Oriented Python Practice
"""

# ---------------- Part 1: Class Definition ---------------- #
class Student:
    """A class representing a student with name, email, and grades."""

    def __init__(self, name, email, grades=None):
        self.name = name
        self.email = email
        self.grades = grades if grades is not None else []

    def add_grade(self, grade):
        """Add a grade to the student's grades list."""
        self.grades.append(grade)
        print(f"Added grade {grade} for {self.name}.")

    def average_grade(self):
        """Return the average of the student's grades."""
        if self.grades:
            return sum(self.grades) / len(self.grades)
        else:
            return 0

    def display_info(self):
        """Print the student's information and grades."""
        print(f"\nStudent Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade():.2f}")

    def grades_tuple(self):
        """Return the grades as a tuple."""
        return tuple(self.grades)


# ---------------- Part 2: Working with Objects ---------------- #
# Create 3 student objects
student1 = Student("Alice Smith", "alice@example.com", [85, 90, 78])
student2 = Student("Bob Johnson", "bob@example.com", [92, 88, 79])
student3 = Student("Charlie Lee", "charlie@example.com", [75, 80, 82])

# Add 2 new grades to each student
for student in [student1, student2, student3]:
    student.add_grade(95)
    student.add_grade(87)

# Display info and average grade
for student in [student1, student2, student3]:
    student.display_info()

# ---------------- Part 3: Dictionary & Set Integration ---------------- #
# Create a dictionary mapping emails to Student objects
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}

# Function to get student by email
def get_student_by_email(email):
    """Retrieve a student object by email safely."""
    student = student_dict.get(email)
    if student:
        print(f"\nFound student with email {email}: {student.name}")
        return student
    else:
        print(f"\nNo student found with email {email}.")
        return None

# Example usage
get_student_by_email("bob@example.com")
get_student_by_email("unknown@example.com")

# Create a set of all unique grades
all_grades = set()
for student in [student1, student2, student3]:
    all_grades.update(student.grades)
print(f"\nAll unique grades across all students: {all_grades}")

# ---------------- Part 4: Tuple Practice ---------------- #
for student in [student1, student2, student3]:
    grades_t = student.grades_tuple()
    print(f"\nGrades as tuple for {student.name}: {grades_t}")
    # Demonstrate immutability
    try:
        grades_t[0] = 100
    except TypeError:
        print("Cannot modify a tuple! It is immutable.")

# ---------------- Part 5: List Operations ---------------- #
for student in [student1, student2, student3]:
    # Remove the last grade
    removed_grade = student.grades.pop()
    print(f"\nRemoved last grade {removed_grade} for {student.name}")
    # Access first and last grade
    if student.grades:
        print(f"First grade: {student.grades[0]}, Last grade: {student.grades[-1]}")
    # Number of grades
    print(f"Number of grades now: {len(student.grades)}")
