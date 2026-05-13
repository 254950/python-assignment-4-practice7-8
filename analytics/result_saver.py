import json

class ResultSaver:
    def __init__(self, result, file_path):
        self.result = result
        self.file_path = file_path

    def save_json(self):
        with open(self.file_path, "w") as file:
            json.dump(self.result, file, indent=4)
        print(f"Result saved to {self.file_path}")