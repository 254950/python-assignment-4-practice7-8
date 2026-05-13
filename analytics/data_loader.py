import csv

class DataLoader:
    def __init__(self, file_name):
        self.file_name = file_name
        self.students = []

    def load(self):
        with open(self.file_name, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.students.append(row)
        print("Students loaded:", len(self.students))

    def preview(self):
        print("\nPreview:\n")
        for student in self.students[:2]:
            print(student)