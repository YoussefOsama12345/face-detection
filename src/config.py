

OUTPUT_IMAGES_DIR = "outputs/images"
OUTPUT_VIDEOS_DIR = "outputs/videos"

# Face Detection Settings
MIN_DETECTION_CONFIDENCE = 0.3  # Lowered from 0.5 for better detection
MODEL_SELECTION = 1  # Changed to full-range model for better detection of various face sizes

# Advanced Detection Settings
ENABLE_MULTI_SCALE_DETECTION = True
MIN_FACE_SIZE = 20  # Minimum face size in pixels
MAX_FACE_SIZE = 1000  # Maximum face size in pixels