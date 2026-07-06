from ultralytics import YOLO

from config import MODEL_PATH, TRACK_CLASSES


class Detector:
    """Wraps the YOLO model for loading and running tracking on frames."""

    def __init__(self, model_path=MODEL_PATH):
        # Load YOLO model
        self.model = YOLO(model_path)

    @property
    def names(self):
        return self.model.names

    def track(self, frame):
        # Run YOLO Tracking
        results = self.model.track(frame, persist=True, classes=TRACK_CLASSES, imgsz=960, conf=0.15)
        return results

    @staticmethod
    def extract_detections(results):
        """
        Extract boxes, class indices, confidences, and track ids from
        a YOLO results object. Returns None if no detections exist.
        """
        if results and results[0].boxes is not None and len(results[0].boxes) > 0:
            # Bounding box coordinates
            boxes = results[0].boxes.xyxy.cpu().numpy()
            # Class IDs
            class_indices = results[0].boxes.cls.int().cpu().tolist()
            # Confidence scores
            confidences = results[0].boxes.conf.cpu().tolist()
            # Tracking IDs
            if results[0].boxes.id is not None:
                track_ids = results[0].boxes.id.int().cpu().tolist()
            else:
                track_ids = [-1] * len(boxes)

            return boxes, track_ids, class_indices, confidences

        return None
