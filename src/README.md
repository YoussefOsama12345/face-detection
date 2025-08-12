# Source Code Documentation

This directory contains the core implementation of the face detection project.

## 📁 Directory Structure

```
src/
├── config.py              # Configuration settings and constants
├── detectors/             # Face detection implementations
│   ├── __init__.py
│   └── face_detector.py   # Main face detection class
└── utils/                 # Utility functions
    ├── __init__.py
    └── drawing_utils.py   # Drawing and visualization utilities
```

## 🔧 Modules Overview

### config.py
Configuration file containing project-wide settings:
- Detection confidence thresholds
- Model selection parameters
- Directory paths
- Output settings

### detectors/face_detector.py
Main face detection implementation using MediaPipe:
- `FaceDetector` class for detecting faces in images
- Configurable detection parameters
- Returns bounding boxes and confidence scores

### utils/drawing_utils.py
Visualization utilities:
- `draw_bbox()` function for drawing bounding boxes
- Confidence score display
- Customizable colors and styles

## 🚀 Usage Examples

### Basic Face Detection
```python
from src.detectors.face_detector import FaceDetector
import cv2

# Initialize detector
detector = FaceDetector()

# Load image
image = cv2.imread('path/to/image.jpg')

# Detect faces
processed_image, faces = detector.detect_faces(image)

# Process results
for face in faces:
    print(f"Face detected with confidence: {face['score']:.2f}")
```

### Custom Configuration
```python
from src.config import MIN_DETECTION_CONFIDENCE

# Adjust detection sensitivity
MIN_DETECTION_CONFIDENCE = 0.8  # More strict detection
```

## 🔍 Code Quality

- **Type Hints**: Functions include type annotations for better code clarity
- **Error Handling**: Comprehensive error handling for robust operation
- **Documentation**: Detailed docstrings for all public functions
- **Modular Design**: Clean separation of concerns between modules

## 🧪 Testing

Each module can be tested independently:
- Unit tests for individual functions
- Integration tests for complete workflows
- Performance benchmarks for optimization

## 📝 Contributing

When adding new features:
1. Follow the existing code structure
2. Add appropriate type hints
3. Include comprehensive docstrings
4. Update this documentation
5. Add tests for new functionality
