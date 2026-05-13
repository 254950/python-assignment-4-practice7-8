import os

class FileManager:
    def __init__(self, file_name):
        self.file_name = file_name

    def check_file(self):
        if os.path.exists(self.file_name):
            print("File found.")
        else:
            print("File not found.")

    def create_output_folder(self):
        if not os.path.exists("output"):
            os.mkdir("output")
            print("Output folder created.")
        else:
            print("Output folder already exists.")