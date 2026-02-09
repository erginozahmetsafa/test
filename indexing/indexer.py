import os
import json
from model.detector import ObjectDetector

class ImageIndexer:
    def __init__(self, image_folder, output_path):
        self.image_folder = image_folder
        self.output_path = output_path
        self.detector = ObjectDetector()

    def build_index(self):
        index = {}

        for file in os.listdir(self.image_folder):
            if file.lower().endswith((".jpg", ".png", ".jpeg")):
                image_path = os.path.join(self.image_folder, file)
                tags = self.detector.detect_objects(image_path)
                index[file] = tags
                print(f"[INDEXED] {file} -> {tags}")

        with open(self.output_path, "w") as f:
            json.dump(index, f, indent=2)

        print(f"\nIndex saved to {self.output_path}")
