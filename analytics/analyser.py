class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class TopStudentsAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        top_students = []
        for student in self.students:
            gpa = float(student["GPA"])
            if gpa >= 3.8:
                top_students.append(student)

        top_10 = []
        for student in top_students[:10]:
            top_10.append({
                "student_id": student["student_id"],
                "gpa": student["GPA"]
            })

        self.result = {
            "total_students": len(self.students),
            "top_students_count": len(top_students),
            "top_10": top_10
        }

    def print_results(self):
        print("=" * 35)
        print("TOP STUDENTS REPORT")
        print("=" * 35)
        super().print_results()
        print("=" * 35)

    def __str__(self):
        return f"TopStudentsAnalyser: Top Students Analysis, {len(self.students)} students"