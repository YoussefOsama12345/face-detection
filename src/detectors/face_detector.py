import cv2
import mediapipe as mp
from src.utils.drawing_utils import draw_bbox
from src.config import MIN_DETECTION_CONFIDENCE, MODEL_SELECTION

class FaceDetector:
    def __init__(self, min_detection_confidence=MIN_DETECTION_CONFIDENCE, model_selection=MODEL_SELECTION):
        self.mp_face_detection = mp.solutions.face_detection
        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=model_selection,
            min_detection_confidence=min_detection_confidence
        )

    def detect_faces(self, image):
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.face_detection.process(image_rgb)

        faces = []
        if results.detections:
            for detection in results.detections:
                bboxC = detection.location_data.relative_bounding_box
                bbox = {
                    "xmin": bboxC.xmin,
                    "ymin": bboxC.ymin,
                    "width": bboxC.width,
                    "height": bboxC.height
                }
                
                score = detection.score[0]
                image = draw_bbox(image, bbox, score)
                faces.append({"bbox": bbox, "score": score})

        return image, faces
