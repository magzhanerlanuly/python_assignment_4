import json
class ResultSaver:
    #Task 4: ResultSaver
    def __init__(self, data, output_path):
        self.data = data
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving JSON: {e}")