"""
Object detection module using YOLO.
"""

class ObjectDetector:
    def __init__(self, model_name, confidence_threshold):
        self.model_name = model_name
        self.confidence_threshold = confidence_threshold

    def detect(self, frame):
        """
        Returns detected objects for a frame.
        """
        pass