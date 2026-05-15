import csv
class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.students = []

    def load(self):
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                data = list(reader)
                self.students = list(filter(lambda x: x['GPA'] != '', data))

                print(f"Successfully loaded {len(self.students)} records.")
        except Exception as e:
            print(f"Error loading CSV: {e}")