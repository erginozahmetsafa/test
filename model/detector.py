from ultralytics import YOLO

class ObjectDetector:
    def __init__(self, model_path="yolov8n.pt"):
        self.model = YOLO(model_path)
        self.class_names = self.model.names

    def detect_objects(self, image_path):
        results = self.model(image_path)[0]
        labels = set()

        if results.boxes is not None:
            for cls in results.boxes.cls:
                labels.add(self.class_names[int(cls)])

        return list(labels)
