class Student:
    def __init__(self, name):
        self.name = name
        self.student_subjects = {}

    def add_subjects(self, new_subject, grade):
        available_subjects = ["English", "Swahili", "Mathematics", "Geography", "Biology", "Chemistry", "Physics", "Business Studies", "Agriculture"]
        if new_subject not in available_subjects:
            return "Subject not available"
        if grade < 0 or grade > 100:
            return "Grade cannot be less than zero or greater than 100"
        if new_subject not in self.student_subjects:
            self.student_subjects[new_subject] = []
        self.student_subjects[new_subject].append(grade)

    def calculate_average(self):
        if not self.student_subjects:
            return "No subjects added yet"
        total = 0
        count = 0
        for grades in self.student_subjects.values():
            total += sum(grades)
            count += len(grades)
        return total / count

    def letter_grade(self):
        average = self.calculate_average()
        if isinstance(average, str):
            return "No grades yet"
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def generate_report(self):
        print("========== STUDENT REPORT ==========")
        print(f"Name        : {self.name}")
        print("-------------------------------------")
        for subject, scores in self.student_subjects.items():
            subj_avg = sum(scores) / len(scores)
            print(f"{subject:<20} | Scores: {scores} | Average: {round(subj_avg, 1)}")
        print("-------------------------------------")
        print(f"Overall grade:     {round(self.calculate_average(), 1)}")
        print(f"Letter grade:      {self.letter_grade()}")
        print("=====================================\n")

    def __str__(self):
        return f"Student: {self.name}, Subjects: {self.student_subjects}"


class GradeBook:
    def __init__(self):
        self.students = {}

    def add_students(self, name):
        if name in self.students:
            return "Student already in gradebook"
        self.students[name] = Student(name)

    def find_students(self, name):
        if name not in self.students:
            return None
        return self.students[name]

    def generate_report(self, name):
        student = self.find_students(name)
        if student is None:
            return "Student not found"
        student.generate_report()

    def all_students_summary(self):
        print("========== ALL STUDENTS SUMMARY ==========")
        print(f"{'Name':<15} | {'Overall Average':^17} | {'Letter Grade':^12}")
        print("------------------------------------------")
        top_student = None
        top_average = -1
        for student in self.students.values():
            avg = student.calculate_average()
            if isinstance(avg, str):
                continue
            letter = student.letter_grade()
            print(f"{student.name:<15} | {round(avg, 1):^17} | {letter:^12}")
            if avg > top_average:
                top_average = avg
                top_student = student.name
        print("------------------------------------------")
        print(f"Top student : {top_student}")
        print("==========================================\n")


# Test block
gradebook = GradeBook()

gradebook.add_students("Lawrence")
gradebook.add_students("Alice")
gradebook.add_students("Brian")

gradebook.find_students("Lawrence").add_subjects("Mathematics", 85)
gradebook.find_students("Lawrence").add_subjects("English", 70)
gradebook.find_students("Lawrence").add_subjects("Biology", 55)

gradebook.find_students("Alice").add_subjects("Chemistry", 92)
gradebook.find_students("Alice").add_subjects("Physics", 95)
gradebook.find_students("Alice").add_subjects("Swahili", 40)

gradebook.find_students("Brian").add_subjects("Geography", 60)
gradebook.find_students("Brian").add_subjects("Agriculture", 45)
gradebook.find_students("Brian").add_subjects("Business Studies", 72)

gradebook.generate_report("Lawrence")
gradebook.generate_report("Alice")
gradebook.generate_report("Brian")

gradebook.all_students_summary()