# Simple Student Marks Analyzer

from array import array

class Student:
    def __init__(self, sid, name, marks, subjects):
        # Store basic details
        self.sid = sid
        self.name = name
        self.marks = array('f', marks)
        self.subjects = subjects

    def total(self):
        # Add up all marks
        return sum(self.marks)

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        # Decide grade based on the average
        avg = self.average()

        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "F"

    def passed(self):
        # A student passes only if every subject has at least 40
        for m in self.marks:
            if m < 40:
                return False
        return True


def predict_next_average(current_avg):
    improvement = (100 - current_avg) * 0.05
    return min(current_avg + improvement, 100)

def manual_input_mode():
    print("\n------------------------------")
    print("      Enter Student Data      ")
    print("------------------------------\n")

    sid = input("Student ID: ").strip()
    name = input("Student Name: ").strip()

    subject_count = int(input("\nHow many subjects? "))

    subjects = []
    marks = []

    for i in range(subject_count):
        sub = input(f"Name of subject {i+1}: ").strip()
        subjects.append(sub)
        m = float(input(f"Marks in {sub}: "))
        marks.append(m)

    student = Student(sid, name, marks, subjects)

    print("\n----------- RESULT -----------")
    print("ID:", student.sid)
    print("Name:", student.name)
    print("Total Marks:", student.total())
    print("Average:", f"{student.average():.2f}")
    print("Grade:", student.grade())
    print("Status:", "Passed" if student.passed() else "Failed")
    print("Next Avg Prediction:", f"{predict_next_average(student.average()):.2f}")
    print("------------------------------\n")

def main():
    print("===================================")
    print("         STUDENT ANALYZER          ")
    print("===================================")
    print("1) Enter marks manually")
    print("===================================")

choice = input("Enter Digit 1: ").strip()

if choice == "1":
    manual_input_mode()
else:
     print("Invalid option. Please restart the program.")

# Run the program
main()
