import csv

class DataLoader:

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):

        try:
            with open(self.filename, 'r', encoding='utf-8') as f:

                reader = csv.DictReader(f)

                self.students = list(reader)

                print(f"Data loaded successfully: {len(self.students)} students")

        except FileNotFoundError:
            print("File not found.")

        return self.students

    def preview(self, n=5):

        print("First 5 rows:")
        print("-" * 30)

        for row in self.students[:n]:

            print(
                f"{row['student_id']} | "
                f"{row['age']} | "
                f"{row['gender']} | "
                f"{row['country']} | "
                f"GPA: {row['GPA']}"
            )