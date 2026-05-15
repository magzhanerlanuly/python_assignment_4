import os
class FileManager:
    #Task 1: FileManager
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: File '{self.filename}' not found.")
            return False

    def create_output_folder(self, folder_name="output"):
        print("Checking output folder....")
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)
            print(f"Output folder created: {folder_name}/")
        else:
            print(f"Output folder already exists: {folder_name}/")